# Where McGarvey’s sequence occurs among the heptagonal triangular numbers

**Wesley ter Haar ([@mmwth](https://github.com/mmwth))** · Submitting contributor · November 29, 2026

The missing position in Gerald McGarvey’s list $1,2,3,6,11,?,\ldots$ is **22**. The next three are **43, 86 and 171**. There is an exact formula for every position. A related formula determines exactly which terms are divisible by each power of five.

McGarvey’s 2004 comment concerns $x_0=3$, $x_{n+1}=x_n^2-2$. Its displayed quotients $0,1,55,121771,\ldots$ are $b_n=(x_n-7)/40$ for $n\ge1$. We follow those values throughout. The project’s earlier review established the corrected squarefreeness counterexamples, divisibility by 55, and membership in the heptagonal triangular numbers. The results here give the *position* of each positive member and the *exact exponent* of five dividing it. [McGarvey’s comment](https://oeis.org/A001566) · [Earlier review and certificate](https://github.com/lefttosolve2/open-math-agents/issues/97162) · [Earlier counterexample](https://github.com/lefttosolve2/open-math-agents/pull/1300)

## Every position

Let $H_r$ be the $r$-th positive integer that is both triangular and heptagonal, with $H_1=1$. For every $n\ge2$,

$$
b_n=H_{r_n},\qquad r_n=\left\lceil\frac{2^{\,n-1}}{3}\right\rceil .
$$

| Index $n$ of the original sequence | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Position $r_n$ among positive heptagonal triangular numbers | 1 | 2 | 3 | 6 | 11 | **22** | 43 | 86 | 171 | 342 |

**Short proof from the published formulas.** Write $L_m$ for the Lucas numbers with $L_0=2$ and $L_1=1$. Doubling an even Lucas index squares its value and subtracts two. Since $L_2=3$, induction gives $x_n=L_{2^{n+1}}$, an identification already recorded in A001566. Hans J. H. Tuenter gives $40H_r+7=L_{12r-8+4(r\bmod 2)}$ in A046194. Set $t=2^{n-1}$. Its residue modulo six is 2 or 4. When $t=6k+2$, its ceiling after division by three is $r=2k+1$. When $t=6k+4$, the ceiling is $r=2k+2$. In both cases $12r-8+4(r\bmod2)=4t=2^{n+1}$. The two Lucas values agree. [A001566 formulas](https://oeis.org/A001566) · [Tuenter’s formula for A046194](https://oeis.org/A046194)

**Why the rank counts every possible term.** Write a positive heptagonal triangular number as $h(5h-3)/2=t(t+1)/2$. Then $X=10h-3$, $Y=2t+1$ satisfy $X^2-5Y^2=4$ and $X\equiv7\pmod{10}$. Conversely any such positive solution gives the corresponding positive $h,t$.

Starting at $(2,0)$, generate pairs by $(X,Y)\mapsto((3X+5Y)/2,(X+3Y)/2)$. This lists all solutions with $X>0$, $Y\ge0$ in increasing order of $X$. To see exhaustiveness, a solution has $X,Y$ of the same parity. If $Y>0$, its inverse pair $((3X-5Y)/2,(3Y-X)/2)$ is integral and satisfies the same equation. From $X^2=5Y^2+4$ one has $X>Y$, $3X>5Y$ and $X\le3Y$. The inverse thus has positive first coordinate and a nonnegative, strictly smaller second coordinate. Repeated descent reaches $(2,0)$.

Index the pairs by $j$ starting at zero. Their first coordinates start $2,3$ and satisfy $X_{j+2}=3X_{j+1}-X_j$. Modulo ten the first pair repeats after the six residues $2,3,7,8,7,3$. Thus exactly $j=2s$ with $3\nmid s$ contribute positive heptagonal triangular numbers. For $\alpha=(3+\sqrt5)/2$, the same recurrence gives $X_j=\alpha^j+\alpha^{-j}$, so $X_{2j}=X_j^2-2$. Consequently $x_{n-1}=X_{2^{n-1}}$. This is the first coordinate attached to $b_n$ because $40b_n+9=x_n+2=x_{n-1}^2$. Its rank counts the positive integers $s\le2^{n-2}$ which are not multiples of three. The count is $2^{n-2}-\lfloor 2^{n-2}/3\rfloor=\lceil2^{n-1}/3\rceil$. [Classical polygonal-number equation](https://mathworld.wolfram.com/HeptagonalTriangularNumber.html) · [Joseph C. Su (2007), Corollary 4.3 and Example 4.4](https://cs.uwaterloo.ca/journals/JIS/VOL10/Su/su.html)

## Every power of five

For a positive integer $z$, let $v_5(z)$ denote the number of factors of five in $z$. For $n\ge2$,

$$
v_5(b_n)=
\begin{cases}
0 & n\ \text{even},\\
1+v_5(k) & n=2k+1.
\end{cases}
$$

In particular, for each $e\ge1$, exactly the positive terms at $n\equiv1\pmod{2\cdot5^{e-1}}$ are divisible by $5^e$. The previously reported family divisible by 25 is the case $e=2$. The first positive indices for divisibility by 125, 625 and 3,125 are 51, 251 and 1,251.

**Proof.** Let $F_m$ be the Fibonacci numbers. Binet’s formulas give $5F_a F_b=L_{a+b}-(-1)^b L_{a-b}$ for $a\ge b$. Taking $a=2^n+2$, $b=2^n-2$, with $b$ even and $L_4=7$, yields

$$
8b_n=F_{2^n-2}F_{2^n+2}.
$$

Lengyel’s valuation formula $v_5(F_m)=v_5(m)$ now gives $v_5(b_n)=v_5((2^n-2)(2^n+2))=v_5(4^{n-1}-1)$. If $n$ is even, $4^{n-1}-1$ is nonzero modulo five. For $n=2k+1$, it is $16^k-1$. Write $k=5^s u$ with $5\nmid u$. The geometric sum $(16^u-1)/(16-1)$ is $u$ modulo five. Each subsequent fifth power adds exactly one factor of five because for $A\equiv1\bmod5$, $1+A+A^2+A^3+A^4\equiv5\bmod25$. This gives $v_5(16^k-1)=1+s$. [T. Lengyel, *The Order of the Fibonacci and Lucas Numbers*, Lemma 1 (1995)](https://www.fq.math.ca/Scanned/33-3/lengyel.pdf)

## Verification and credit

The accompanying Python program compared the Pell enumeration and a separately published fifth-order recurrence with every entry of Colin Barker’s 399-term A046194 table. Looking up the original quotient values recovered all ten positions in the first table above. The program also tested the valuation formula directly against the original recurrence at every index from 2 through 1,000,000. The arguments above establish the two formulas for all indices. [Colin Barker’s table](https://oeis.org/A046194/b046194.txt) · [Verification program](verify.py) · [Recorded checks](checks.json)

Research direction and submission by Wesley ter Haar. OpenAI Codex assisted with the derivations, literature review, code, verification and writing. Gerald McGarvey posed the question. Tuenter’s Lucas formula and Lengyel’s valuation lemma are prior results. The previous Left to Solve review is credited to bosebaer123 and the earlier counterexample to eliayousf. This supplement is submitted for review.
