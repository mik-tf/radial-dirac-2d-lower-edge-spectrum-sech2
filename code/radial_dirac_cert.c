/*
 * Zero-libm C99 directed-rounding interval certifier for:
 *   "Exact Lower-Edge Threshold Spectrum, Endpoint Classification, and Certified
 *    Hyperbolic-Secant Enclosure for Two-Dimensional Radial Massive Dirac Wells"
 *
 * Strictly zero external math functions (-lm is NOT linked).
 * Uses x86_64 SSE2 MXCSR upward rounding (RC = +inf) with negated lower bounds
 * [-n, h], plus exact 64-bit integer rational arithmetic for exact polynomial
 * and factorial-tail certificates, and prints binary64 bounds via %a hex.
 */

#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ---- SSE2 MXCSR upward rounding (no libm fesetround needed) ---- */
static unsigned int get_mxcsr(void) {
    unsigned int csr = 0;
    __asm__ __volatile__("stmxcsr %0" : "=m"(csr));
    return csr;
}

static void set_mxcsr(unsigned int csr) {
    __asm__ __volatile__("ldmxcsr %0" : : "m"(csr));
}

static unsigned int enter_upward_rounding(void) {
    unsigned int orig = get_mxcsr();
    /* Bits 13-14 = 10b (round toward +inf = 0x4000); mask bits 13-14 = 0x6000 */
    unsigned int up = (orig & ~0x6000U) | 0x4000U;
    set_mxcsr(up);
    return orig;
}

/* Prevent constant folding across MXCSR rounding mode */
static double barrier(double x) {
    __asm__ __volatile__("" : "+x"(x));
    return x;
}

/* Interval [lo, hi] stored as { lo_neg = -lo, hi = hi } under RC = +inf */
typedef struct {
    double n; /* -lo */
    double h; /*  hi */
} iv_t;

static iv_t iv_point(double x) {
    iv_t r;
    r.n = -x;
    r.h = x;
    return r;
}

static iv_t iv_make(double lo, double hi) {
    iv_t r;
    r.n = -lo;
    r.h = hi;
    return r;
}

static double iv_lo(iv_t a) { return -a.n; }
static double iv_hi(iv_t a) { return a.h; }

static iv_t iv_add(iv_t a, iv_t b) {
    iv_t r;
    r.n = barrier(a.n + b.n);
    r.h = barrier(a.h + b.h);
    return r;
}

static iv_t iv_sub(iv_t a, iv_t b) {
    iv_t r;
    r.n = barrier(a.n + b.h);
    r.h = barrier(a.h + b.n);
    return r;
}

static double fmax4(double a, double b, double c, double d) {
    double m1 = a > b ? a : b;
    double m2 = c > d ? c : d;
    return m1 > m2 ? m1 : m2;
}

static iv_t iv_mul(iv_t a, iv_t b) {
    double alo = -a.n, ahi = a.h;
    double blo = -b.n, bhi = b.h;
    double p1 = barrier(alo * blo), p2 = barrier(alo * bhi);
    double p3 = barrier(ahi * blo), p4 = barrier(ahi * bhi);
    double q1 = barrier((-alo) * blo), q2 = barrier((-alo) * bhi);
    double q3 = barrier((-ahi) * blo), q4 = barrier((-ahi) * bhi);
    iv_t r;
    r.h = fmax4(p1, p2, p3, p4);
    r.n = fmax4(q1, q2, q3, q4);
    return r;
}

static iv_t iv_div_pos(iv_t a, iv_t b) {
    /* Assumes b_lo > 0 */
    double alo = -a.n, ahi = a.h;
    double blo = -b.n, bhi = b.h;
    iv_t r;
    double hi1 = barrier(ahi / blo), hi2 = barrier(ahi / bhi);
    double lo_n1 = barrier((-alo) / blo), lo_n2 = barrier((-alo) / bhi);
    r.h = hi1 > hi2 ? hi1 : hi2;
    r.n = lo_n1 > lo_n2 ? lo_n1 : lo_n2;
    return r;
}

static iv_t iv_rat(int64_t num, int64_t den) {
    if (den < 0) { num = -num; den = -den; }
    double dnum = (double)num;
    double dden = (double)den;
    iv_t r;
    r.h = barrier(dnum / dden);
    r.n = barrier((-dnum) / dden);
    return r;
}

/* Zero-libm interval sqrt for a >= 0 using monotone bisection (62 steps) */
static iv_t iv_sqrt(iv_t a) {
    double alo = iv_lo(a);
    double ahi = iv_hi(a);
    if (alo < 0.0) alo = 0.0;
    if (ahi <= 0.0) return iv_point(0.0);

    double lo_L = 0.0;
    double lo_R = alo > 1.0 ? alo : 1.0;
    for (int k = 0; k < 62; k++) {
        double mid = 0.5 * (lo_L + lo_R);
        if (mid == lo_L || mid == lo_R) break;
        double m2_hi = barrier(mid * mid);
        if (m2_hi <= alo) {
            lo_L = mid;
        } else {
            lo_R = mid;
        }
    }

    double hi_L = 0.0;
    double hi_R = ahi > 1.0 ? ahi : 1.0;
    for (int k = 0; k < 62; k++) {
        double mid = 0.5 * (hi_L + hi_R);
        if (mid == hi_L || mid == hi_R) break;
        double m2_lo = -barrier((-mid) * mid);
        if (m2_lo >= ahi) {
            hi_R = mid;
        } else {
            hi_L = mid;
        }
    }
    return iv_make(lo_L, hi_R);
}

static int iv_overlap(iv_t a, iv_t b) {
    return iv_lo(a) <= iv_hi(b) && iv_lo(b) <= iv_hi(a);
}

/* ---- Exact 64-bit Rational Arithmetic ---- */
typedef struct {
    int64_t num;
    int64_t den; /* > 0 */
} rat_t;

static int64_t gcd64(int64_t a, int64_t b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

static rat_t rat_make(int64_t n, int64_t d) {
    if (d < 0) { n = -n; d = -d; }
    int64_t g = gcd64(n, d);
    rat_t r = { n / g, d / g };
    return r;
}

static rat_t rat_add(rat_t a, rat_t b) {
    int64_t g = gcd64(a.den, b.den);
    int64_t da = a.den / g;
    int64_t db = b.den / g;
    return rat_make(a.num * db + b.num * da, da * b.den);
}

static rat_t rat_sub(rat_t a, rat_t b) {
    int64_t g = gcd64(a.den, b.den);
    int64_t da = a.den / g;
    int64_t db = b.den / g;
    return rat_make(a.num * db - b.num * da, da * b.den);
}

static rat_t rat_mul(rat_t a, rat_t b) {
    int64_t g1 = gcd64(a.num, b.den);
    int64_t g2 = gcd64(b.num, a.den);
    return rat_make((a.num / g1) * (b.num / g2), (a.den / g2) * (b.den / g1));
}

static int rat_gt(rat_t a, rat_t b) {
    rat_t d = rat_sub(a, b);
    return d.num > 0;
}

/* ---- Module 1: Lorentzian Threshold Ladder, Pairing & Marginal L2 ---- */
static iv_t v_thresh_iv(int n, int l, iv_t m) {
    int al = l < 0 ? -l : l;
    int A = 2 * n + al + 1;
    iv_t A_iv = iv_point((double)A);
    iv_t lp1_sq = iv_point((double)((l + 1) * (l + 1)));
    iv_t rad = iv_add(iv_mul(m, m), iv_add(iv_mul(iv_point(2.0 * (double)A), m), lp1_sq));
    return iv_add(A_iv, iv_add(m, iv_sqrt(rad)));
}

static int check_lorentzian_ladder(int sabotage_pairing, int sabotage_marginal, int verbose) {
    int ok = 1;
    int ms_num[3] = {1, 1, 2};
    int ms_den[3] = {2, 1, 1};
    int ls[4] = {-2, -1, 0, 1};

    if (verbose) printf("=== 1. Lorentzian Threshold Ladder & Channel Pairing (zero-libm iv) ===\n");
    for (int mi = 0; mi < 3; mi++) {
        iv_t m = iv_rat(ms_num[mi], ms_den[mi]);
        for (int li = 0; li < 4; li++) {
            int l = ls[li];
            for (int n = 0; n < 2; n++) {
                iv_t v = v_thresh_iv(n, l, m);
                if (verbose) {
                    printf("  m=%d/%d l=%+d n=%d : v in [%a, %a]\n",
                           ms_num[mi], ms_den[mi], l, n, iv_lo(v), iv_hi(v));
                }
            }
        }
        for (int l = 0; l <= 2; l++) {
            for (int n = 0; n <= 1; n++) {
                int target_n = sabotage_pairing ? n : (n + 1);
                iv_t v1 = v_thresh_iv(n, -l - 2, m);
                iv_t v2 = v_thresh_iv(target_n, l, m);
                if (!iv_overlap(v1, v2)) {
                    if (verbose) {
                        printf("  FAIL pairing m=%d/%d l=%d n=%d: [%a,%a] vs [%a,%a]\n",
                               ms_num[mi], ms_den[mi], l, n, iv_lo(v1), iv_hi(v1), iv_lo(v2), iv_hi(v2));
                    }
                    ok = 0;
                }
            }
        }
    }

    {
        iv_t m_marg = iv_rat(1, 6);
        iv_t v_marg = v_thresh_iv(0, -1, m_marg);
        iv_t s_marg = iv_sqrt(iv_mul(iv_point(2.0), iv_mul(m_marg, v_marg)));
        if (!iv_overlap(s_marg, iv_point(1.0))) ok = 0;
        if (verbose) printf("  Marginal l=-1, n=0, m=1/6:  s in [%a, %a] (contains 1)\n", iv_lo(s_marg), iv_hi(s_marg));

        iv_t m_sub = iv_rat(1, 10);
        iv_t v_sub = v_thresh_iv(0, -1, m_sub);
        iv_t s_sub = iv_sqrt(iv_mul(iv_point(2.0), iv_mul(m_sub, v_sub)));
        if (sabotage_marginal) {
            if (!(iv_lo(s_sub) > 1.0)) ok = 0;
        } else {
            if (!(iv_hi(s_sub) < 1.0)) ok = 0;
        }
        if (verbose) printf("  Non-L2   l=-1, n=0, m=1/10: s in [%a, %a] (< 1)\n", iv_lo(s_sub), iv_hi(s_sub));

        iv_t m_sup = iv_rat(1, 4);
        iv_t v_sup = v_thresh_iv(0, -1, m_sup);
        iv_t s_sup = iv_sqrt(iv_mul(iv_point(2.0), iv_mul(m_sup, v_sup)));
        if (!(iv_lo(s_sup) > 1.0)) ok = 0;
        if (verbose) printf("  L2       l=-1, n=0, m=1/4:  s in [%a, %a] (> 1)\n", iv_lo(s_sup), iv_hi(s_sup));
    }
    return ok;
}

/* ---- Module 2: sech^2 Lower-Bound Polynomial & Outer-Cap Certificate (m = 1, l = 0) ---- */
/*
 * Polynomial multiplier K(r) = r * (a + b * x + c * x^2), x = r^2:
 *   K'(r) + K(r)/r = 2*a + 4*b*x + 6*c*x^2
 *   L(x) = 2 + K'(r) + K(r)/r = (2 + 2*a) + 4*b*x + 6*c*x^2
 *   C4(x) = 1 + x + x^2/3 + 2*x^3/45 + x^4/315 <= cosh^2(r)
 *   R(x) = v * (1 + x * (a + b*x + c*x^2)^2)
 * P(x) = L(x)*C4(x) - R(x) = sum_{k=0}^6 p_k x^k.
 */
static int check_sech2_lower(rat_t v, rat_t a, rat_t b, rat_t c, int verbose) {
    rat_t C4[5];
    C4[0] = rat_make(1, 1);
    C4[1] = rat_make(1, 1);
    C4[2] = rat_make(1, 3);
    C4[3] = rat_make(2, 45);
    C4[4] = rat_make(1, 315);

    rat_t L[3];
    L[0] = rat_add(rat_make(2, 1), rat_mul(rat_make(2, 1), a));
    L[1] = rat_mul(rat_make(4, 1), b);
    L[2] = rat_mul(rat_make(6, 1), c);

    /* Q(x) = a + b*x + c*x^2, Q2(x) = Q(x)^2 (degree 4) */
    rat_t Q[3] = {a, b, c};
    rat_t Q2[5];
    for (int k = 0; k < 5; k++) Q2[k] = rat_make(0, 1);
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            Q2[i + j] = rat_add(Q2[i + j], rat_mul(Q[i], Q[j]));
        }
    }
    rat_t R[6];
    R[0] = v;
    for (int k = 0; k < 5; k++) {
        R[k + 1] = rat_mul(v, Q2[k]);
    }

    rat_t P[7];
    for (int k = 0; k < 7; k++) P[k] = rat_make(0, 1);
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 5; j++) {
            P[i + j] = rat_add(P[i + j], rat_mul(L[i], C4[j]));
        }
    }
    for (int k = 0; k < 6; k++) {
        P[k] = rat_sub(P[k], R[k]);
    }

    /* Cross-check with MXCSR directed-rounding binary64 intervals */
    iv_t v_iv = iv_rat(v.num, v.den);
    iv_t a_iv = iv_rat(a.num, a.den);
    iv_t b_iv = iv_rat(b.num, b.den);
    iv_t c_iv = iv_rat(c.num, c.den);
    iv_t C4_iv[5] = { iv_rat(1,1), iv_rat(1,1), iv_rat(1,3), iv_rat(2,45), iv_rat(1,315) };
    iv_t L_iv[3] = {
        iv_add(iv_point(2.0), iv_mul(iv_point(2.0), a_iv)),
        iv_mul(iv_point(4.0), b_iv),
        iv_mul(iv_point(6.0), c_iv)
    };
    iv_t Q_iv[3] = {a_iv, b_iv, c_iv};
    iv_t Q2_iv[5];
    for (int k = 0; k < 5; k++) Q2_iv[k] = iv_point(0.0);
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            Q2_iv[i + j] = iv_add(Q2_iv[i + j], iv_mul(Q_iv[i], Q_iv[j]));
        }
    }
    iv_t R_iv[6];
    R_iv[0] = v_iv;
    for (int k = 0; k < 5; k++) R_iv[k + 1] = iv_mul(v_iv, Q2_iv[k]);

    iv_t P_iv[7];
    for (int k = 0; k < 7; k++) P_iv[k] = iv_point(0.0);
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 5; j++) {
            P_iv[i + j] = iv_add(P_iv[i + j], iv_mul(L_iv[i], C4_iv[j]));
        }
    }
    for (int k = 0; k < 6; k++) {
        P_iv[k] = iv_sub(P_iv[k], R_iv[k]);
    }

    int all_pos = 1;
    if (verbose) printf("=== 2. sech^2 Lower-Bound Polynomial & Outer-Cap Certificate (v=%lld/%lld) ===\n",
                        (long long)v.num, (long long)v.den);
    for (int k = 0; k < 7; k++) {
        int pos = (P[k].num > 0) && (iv_lo(P_iv[k]) > 0.0);
        if (!pos) all_pos = 0;
        if (verbose) {
            printf("  P[%d] = %lld/%lld  iv in [%a, %a]  >0? %s\n",
                   k, (long long)P[k].num, (long long)P[k].den,
                   iv_lo(P_iv[k]), iv_hi(P_iv[k]), pos ? "YES" : "NO");
        }
    }

    /* Outer cap at R = 10 (x = 100): K(10) = 10*(a + 100*b + 10000*c) */
    iv_t K10 = iv_mul(iv_point(10.0),
                      iv_add(a_iv, iv_add(iv_mul(iv_point(100.0), b_iv), iv_mul(iv_point(10000.0), c_iv))));
    /* cosh^2(10) = (1 + cosh(20))/2 >= (1 + sum_{j=0}^{10} 20^{2j}/(2j)!)/2 */
    iv_t ch20_sum = iv_point(1.0);
    iv_t term = iv_point(1.0);
    for (int j = 1; j <= 10; j++) {
        double den = (double)((2 * j) * (2 * j - 1));
        term = iv_div_pos(iv_mul(term, iv_point(400.0)), iv_point(den));
        ch20_sum = iv_add(ch20_sum, term);
    }
    iv_t cosh2_10_lo = iv_div_pos(iv_add(iv_point(1.0), ch20_sum), iv_point(2.0));
    iv_t ext_loss = iv_div_pos(iv_mul(v_iv, iv_add(iv_point(1.0), iv_mul(K10, K10))), cosh2_10_lo);
    iv_t ext_floor = iv_sub(iv_point(2.0), ext_loss);
    if (!(iv_lo(ext_floor) > 0.03)) all_pos = 0;
    if (verbose) {
        printf("  Outer cap R=10: K(10) in [%a, %a], cosh^2(10) >= %a, ext_floor in [%a, %a] (> 0.03)\n",
               iv_lo(K10), iv_hi(K10), iv_lo(cosh2_10_lo), iv_lo(ext_floor), iv_hi(ext_floor));
    }

    return all_pos;
}

/* ---- Module 3: sech^2 Upper-Bound Factorial-Tail Certificate (m = 1, l = 0) ---- */
static int check_sech2_upper(rat_t v, int J_trunc, int verbose) {
    rat_t ratio_at_J = rat_make(J_trunc + 2, (2 * J_trunc + 2) * (2 * J_trunc + 1));
    int ratio_ok = !rat_gt(ratio_at_J, rat_make(1, 20));

    rat_t T = rat_make(1, 1);
    rat_t sumT = T;
    iv_t T_iv = iv_point(1.0);
    iv_t sumT_iv = T_iv;

    for (int j = 1; j <= J_trunc; j++) {
        rat_t fac = rat_make(j + 1, (2 * j) * (2 * j - 1));
        T = rat_mul(T, fac);
        sumT = rat_add(sumT, T);

        iv_t fac_iv = iv_rat(j + 1, (2 * j) * (2 * j - 1));
        T_iv = iv_mul(T_iv, fac_iv);
        sumT_iv = iv_add(sumT_iv, T_iv);
    }

    rat_t K_bound = rat_mul(rat_make(1, 2),
                            rat_add(rat_make(1, 1),
                                    rat_add(sumT, rat_mul(T, rat_make(1, 19)))));
    rat_t rhs = rat_sub(rat_mul(rat_mul(v, v), rat_make(1, 5)),
                        rat_mul(v, rat_make(1, 2)));

    iv_t v_iv = iv_rat(v.num, v.den);
    iv_t K_iv = iv_mul(iv_rat(1, 2),
                       iv_add(iv_point(1.0),
                              iv_add(sumT_iv, iv_div_pos(T_iv, iv_point(19.0)))));
    iv_t rhs_iv = iv_sub(iv_div_pos(iv_mul(v_iv, v_iv), iv_point(5.0)),
                         iv_div_pos(v_iv, iv_point(2.0)));

    int energy_neg = rat_gt(rhs, K_bound) && (iv_hi(K_iv) < iv_lo(rhs_iv));
    if (verbose) {
        printf("=== 3. sech^2 Upper-Bound Factorial-Tail Certificate (v=%lld/%lld, J=%d) ===\n",
               (long long)v.num, (long long)v.den, J_trunc);
        printf("  T_{J+1}/T_J = %lld/%lld <= 1/20? %s\n",
               (long long)ratio_at_J.num, (long long)ratio_at_J.den, ratio_ok ? "YES" : "NO");
        printf("  K_bound = %lld/%lld  iv in [%a, %a]\n",
               (long long)K_bound.num, (long long)K_bound.den, iv_lo(K_iv), iv_hi(K_iv));
        printf("  RHS     = %lld/%lld  iv in [%a, %a]\n",
               (long long)rhs.num, (long long)rhs.den, iv_lo(rhs_iv), iv_hi(rhs_iv));
        printf("  K_bound < RHS? %s\n", energy_neg ? "YES" : "NO");
    }
    return ratio_ok && energy_neg;
}

/* ---- Paired Control & Sabotage Suite (--selftest) ---- */
static int run_selftest(void) {
    printf("=== 4. Paired Control and Sabotage Tests (6/6 Pairs) ===\n");
    rat_t v_lo = rat_make(17, 4);
    rat_t a_lo = rat_make(113, 100);
    rat_t b_lo = rat_make(3, 10);
    rat_t c_lo = rat_make(11, 200);
    rat_t v_hi = rat_make(219, 50);

    int control_ok = 1;
    control_ok &= check_lorentzian_ladder(0, 0, 0);
    control_ok &= check_sech2_lower(v_lo, a_lo, b_lo, c_lo, 0);
    control_ok &= check_sech2_upper(v_hi, 6, 0);
    printf("  [CONTROL] Unsabotaged baseline certificate: %s\n", control_ok ? "PASS" : "FAIL");
    if (!control_ok) return 1;
    assert(control_ok && "unsabotaged control must pass");

    int sab1 = check_sech2_lower(rat_make(43, 10), a_lo, b_lo, c_lo, 0);
    int sab2 = check_sech2_lower(v_lo, a_lo, rat_make(1, 5), c_lo, 0);
    int sab3 = check_sech2_upper(rat_make(217, 50), 6, 0);
    int sab4 = check_sech2_upper(v_hi, 4, 0);
    int sab5 = check_lorentzian_ladder(0, 1, 0);
    int sab6 = check_lorentzian_ladder(1, 0, 0);

    printf("  [SABOTAGE 1] Lower v=43/10 (> 4.279):             %s\n", !sab1 ? "REJECTED" : "UNEXPECTED PASS");
    printf("  [SABOTAGE 2] Lower b=1/5 (breaks P[1]):           %s\n", !sab2 ? "REJECTED" : "UNEXPECTED PASS");
    printf("  [SABOTAGE 3] Upper v=217/50 (v^2/5-v/2 < K_bound): %s\n", !sab3 ? "REJECTED" : "UNEXPECTED PASS");
    printf("  [SABOTAGE 4] Upper J=4 (ratio 1/15 > 1/20):       %s\n", !sab4 ? "REJECTED" : "UNEXPECTED PASS");
    printf("  [SABOTAGE 5] Marginal s>1 at m=1/10, l=-1:        %s\n", !sab5 ? "REJECTED" : "UNEXPECTED PASS");
    printf("  [SABOTAGE 6] Broken pairing v_n(-l-2)=v_n(l):     %s\n", !sab6 ? "REJECTED" : "UNEXPECTED PASS");

    assert(!sab1 && !sab2 && !sab3 && !sab4 && !sab5 && !sab6 && "sabotaged mutants must fail");
    if (sab1 || sab2 || sab3 || sab4 || sab5 || sab6) return 2;
    printf("  All 6/6 paired control+sabotage tests PASSED.\n");
    return 0;
}

int main(int argc, char **argv) {
    unsigned int orig_csr = enter_upward_rounding();
    int selftest_only = (argc >= 2 && strcmp(argv[1], "--selftest") == 0);

    int status = 0;
    if (!selftest_only) {
        int ok1 = check_lorentzian_ladder(0, 0, 1);
        int ok2 = check_sech2_lower(rat_make(17, 4), rat_make(113, 100), rat_make(3, 10), rat_make(11, 200), 1);
        int ok3 = check_sech2_upper(rat_make(219, 50), 6, 1);
        if (!ok1 || !ok2 || !ok3) status = 1;
    }
    int st = run_selftest();
    if (st != 0) status = st;

    set_mxcsr(orig_csr);
    if (status == 0) {
        printf("\nALL C99 ZERO-LIBM INTERVAL CERTIFICATES PASSED (FMA=0).\n");
    }
    return status;
}
