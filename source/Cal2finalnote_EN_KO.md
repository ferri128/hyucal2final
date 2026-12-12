# Part I · Calculus II — Concepts and Worked Examples

**Sections 12.3, 12.5–12.7, and 13.1–13.9**

## Contents

1. §12.3 Double Integrals in Polar Coordinates
2. §12.5 Triple Integrals
3. §12.6 Triple Integrals in Cylindrical Coordinates
4. §12.7 Triple Integrals in Spherical Coordinates
5. §13.1 Vector Fields
6. §13.2 Line Integrals
7. §13.3 The Fundamental Theorem for Line Integrals
8. §13.4 Green’s Theorem
9. §13.5 Curl and Divergence
10. §13.6 Parametric Surfaces and Their Areas
11. §13.7 Surface Integrals
12. §13.8 Stokes’ Theorem
13. §13.9 The Divergence Theorem
14. Practice Problems and Solutions

## Choosing a Method

For a multiple integral, sketch the region before choosing coordinates. For a line or surface integral, read the differential first. It tells you whether to measure length or area, follow a tangent, or project onto a normal. Each section ends with a question to explore. The five practice problems at the end have complete solutions.

| Quantity | Look for | Method |
|--------------------|------------------------|-----------------------------------|
| Area, volume, or mass | A disk, an axis of symmetry, or distance from the origin | Polar, cylindrical, or spherical coordinates |
| Wire mass or surface area | $ds$ or $dS$ | Speed or the magnitude of a cross product |
| Work or circulation | $\mathbf{F}\cdot d\mathbf{r}$ | A potential difference, Green’s theorem, or Stokes’ theorem |
| Flux of a curl | $(\nabla\times\mathbf{F})\cdot d\mathbf{S}$ | Stokes’ theorem on the boundary |
| Flux of a vector field | $\mathbf{F}\cdot d\mathbf{S}$ | Direct integration or the divergence theorem for a closed surface |

**Notation.** Unless otherwise specified, $r$ is the distance to the $z$-axis, $\rho$ is the distance to the origin, and $\delta$ denotes mass density. The azimuthal angle $\theta$ is measured from the positive $x$-axis in the $xy$-plane. The polar angle $\phi$ is measured from the positive $z$-axis. A $C^1$ function has continuous first partial derivatives.

## 1. §12.3 Double Integrals in Polar Coordinates

### 1.1 Key Concepts

**Polar and Cartesian Coordinates**

For $r\ge0$, the conversion formulas are

$$
\begin{aligned}
x&=r\cos\theta,\qquad y=r\sin\theta, \\
r^2&=x^2+y^2,\qquad \tan\theta=\frac{y}{x}\quad(x\ne0).
\end{aligned}
$$

**Polar Rectangle**

A polar rectangle has constant radial and angular bounds, with $0\le a\le b$ and $0\le\beta-\alpha\le2\pi$.

$$
R=\{(r,\theta)\mid a\le r\le b,\ \alpha\le\theta\le\beta\}.
$$

The area element is $dA=r\,dr\,d\theta$. Thus

$$
\iint_R f(x, y) \, dA = \int_\alpha^\beta \int_a^b f(r\cos\theta, r\sin\theta) \, r \, dr \, d\theta
$$

**General Polar Regions**

If each ray from the origin in the angular range meets $D$ in a single interval, the radial bounds may depend on $\theta$.

$$
D=\{(r,\theta)\mid \alpha\le\theta\le\beta,\ h_1(\theta)\le r\le h_2(\theta)\}.
$$

$$
\iint_D f(x, y) \, dA = \int_\alpha^\beta \int_{h_1(\theta)}^{h_2(\theta)} f(r\cos\theta, r\sin\theta) \, r \, dr \, d\theta
$$

To find the area, set $f(x,y)=1$. When $h_1(\theta)=0$ and $h_2(\theta)=h(\theta)$, this gives

$$
\begin{aligned}
A(D) &= \iint_D 1 \, dA \\
  &= \int_\alpha^\beta \int_0^{h(\theta)} r \, dr \, d\theta \\
  &= \int_\alpha^\beta \frac{1}{2}[h(\theta)]^2 \, d\theta
\end{aligned}
$$

### 1.2 Worked Examples

#### Example 1 · Integrating over a Half Annulus

Let $R$ be the region in the upper half-plane $y \ge 0$ between the circles $x^2 + y^2 = 1$ and $x^2 + y^2 = 4$. Evaluate $\iint_R (3x + 4y^2) \, dA$.

**Solution**

The radii range from 1 to 2, and the angle sweeps out a half turn. Thus $R=\{(r,\theta)\mid 1\le r\le2,\ 0\le\theta\le\pi\}$.

$$
\begin{aligned}
I &= \iint_R (3x + 4y^2) \, dA \\
  &= \int_0^\pi \int_1^2 (3r\cos\theta + 4r^2\sin^2\theta) \, r \, dr \, d\theta \\
  &= \int_0^\pi \left[ r^3\cos\theta + r^4\sin^2\theta \right]_{r=1}^{r=2} d\theta \\
  &= \int_0^\pi (7\cos\theta + 15\sin^2\theta) \, d\theta
\end{aligned}
$$

Use the half-angle identity $\sin^2\theta=\frac{1}{2}(1-\cos 2\theta)$ to integrate the last term.

$$
\begin{aligned}
I &= \int_0^\pi \left[7\cos\theta+\frac{15}{2}(1-\cos 2\theta)\right]d\theta \\
  &= \left[7\sin\theta+\frac{15}{2}\theta-\frac{15}{4}\sin 2\theta\right]_0^\pi \\
  &= \frac{15\pi}{2}
\end{aligned}
$$

#### Example 2 · Volume over an Off-Center Disk

Find the volume of the solid below the paraboloid $z = x^2 + y^2$, above the $xy$-plane, and inside the cylinder $x^2 + y^2 = 2x$.

**Solution**

Completing the square gives $(x - 1)^2 + y^2 = 1$. In polar coordinates the boundary satisfies $r^2 = 2r\cos\theta$. The origin ($r=0$) lies on the circle. At every other point, dividing by the radius gives $r = 2\cos\theta$.

The base $D$ lies in the right half-plane. Its polar bounds are

$$
-\frac{\pi}{2}\le\theta\le\frac{\pi}{2},\qquad 0\le r\le2\cos\theta.
$$

$$
\begin{aligned}
V &= \iint_D (x^2 + y^2) \, dA \\
  &= \int_{-\pi/2}^{\pi/2} \int_0^{2\cos\theta} r^2 \cdot r \, dr \, d\theta \\
  &= \int_{-\pi/2}^{\pi/2} \left[ \frac{r^4}{4} \right]_0^{2\cos\theta} d\theta \\
  &= 4 \int_{-\pi/2}^{\pi/2} \cos^4\theta \, d\theta \\
  &= 8 \int_0^{\pi/2} \left( \frac{1 + \cos 2\theta}{2} \right)^2 d\theta
\end{aligned}
$$

The last step uses even symmetry. Applying the half-angle identity once more gives

$$
\begin{aligned}
V &= 2 \int_0^{\pi/2} \left[ 1 + 2\cos 2\theta + \frac{1}{2}(1 + \cos 4\theta) \right] d\theta \\
  &= 2 \left[ \frac{3}{2}\theta + \sin 2\theta + \frac{1}{8}\sin 4\theta \right]_0^{\pi/2} \\
  &= \frac{3\pi}{2}
\end{aligned}
$$

### 1.3 Think Further — Why does the area element include $r$?

An angle $d\theta$ cuts off an arc of length $r\,d\theta$. Multiply by the radial thickness $dr$ to get the area of a thin annular sector to first order. As a check, a disk of radius $a$ has area $\int_0^{2\pi}\int_0^a r\,dr\,d\theta=\pi a^2$.

> **Caution.** The equation $\tan\theta=y/x$ is valid only for $x\ne0$ and does not determine the quadrant. For example, $(-1,1)$ has angle $3\pi/4$. In Example 2, $0\le r\le2\cos\theta$ requires $\cos\theta\ge0$, so the rays sweep only the right half-plane.

---

## 2. §12.5 Triple Integrals

### 2.1 Key Concepts

**Fubini’s Theorem**

If $f$ is continuous on a rectangular box $B = [a, b] \times [c, d] \times [r, s]$, all six orders of integration give the same value. For example,

$$
\iiint_B f(x, y, z) \, dV = \int_r^s \int_c^d \int_a^b f(x, y, z) \, dx \, dy \, dz
$$

**Projections of a Solid**

Project the solid $E$ onto a coordinate plane to obtain $D$. Integrate first in the direction perpendicular to that plane.

**Type 1 · Projection onto the $xy$-plane**

$$
E=\{(x,y,z)\mid (x,y)\in D,\ u_1(x,y)\le z\le u_2(x,y)\}.
$$

$$
\iiint_E f(x, y, z) \, dV = \iint_D \left[ \int_{u_1(x, y)}^{u_2(x, y)} f(x, y, z) \, dz \right] dA
$$

**Type 2 · Projection onto the $yz$-plane**

$$
E=\{(x,y,z)\mid (y,z)\in D,\ u_1(y,z)\le x\le u_2(y,z)\}.
$$

$$
\iiint_E f(x, y, z) \, dV = \iint_D \left[ \int_{u_1(y, z)}^{u_2(y, z)} f(x, y, z) \, dx \right] dA
$$

**Type 3 · Projection onto the $xz$-plane**

$$
E=\{(x,y,z)\mid (x,z)\in D,\ u_1(x,z)\le y\le u_2(x,z)\}.
$$

$$
\iiint_E f(x, y, z) \, dV = \iint_D \left[ \int_{u_1(x, z)}^{u_2(x, z)} f(x, y, z) \, dy \right] dA
$$

> **Caution.** In an iterated triple integral, the innermost limits may depend on two variables and the middle limits on one. The outermost limits must be constant.

Integrating $1$ gives the volume $V(E)=\iiint_E 1\,dV$.

### 2.2 Worked Examples

#### Example 1 · A Type 1 Tetrahedron

The planes $x = 0, \; y = 0, \; z = 0, \; x + y + z = 1$ bound a tetrahedron $E$. Evaluate $\iiint_E z \, dV$.

**Solution**

The lower and upper faces are $z = 0$ and $z = 1 - x - y$. The projection $D$ onto the $xy$-plane is the triangle $0 \le x \le 1, \; 0 \le y \le 1 - x$.

$$
\begin{aligned}
\iiint_E z \, dV &= \int_0^1 \int_0^{1-x} \int_0^{1-x-y} z \, dz \, dy \, dx \\
  &= \frac{1}{2} \int_0^1 \int_0^{1-x} (1 - x - y)^2 \, dy \, dx \\
  &= \frac{1}{2} \int_0^1 \left[ -\frac{(1 - x - y)^3}{3} \right]_{y=0}^{y=1-x} dx \\
  &= \frac{1}{6} \int_0^1 (1 - x)^3 \, dx \\
  &= \frac{1}{6} \left[ -\frac{(1 - x)^4}{4} \right]_0^1 = \frac{1}{24}
\end{aligned}
$$

#### Example 2 · Polar Coordinates in the $xz$-Plane

The paraboloid $y = x^2 + z^2$ and the plane $y = 4$ enclose a solid $E$. Evaluate $\iiint_E \sqrt{x^2 + z^2} \, dV$.

**Solution**

Use a Type 3 description. The lower and upper limits for $y$ are $x^2+z^2$ and $4$. The projection onto the $xz$-plane is the disk $D_3=\{(x,z)\mid x^2+z^2\le4\}$.

$$
\begin{aligned}
I &= \iiint_E \sqrt{x^2 + z^2} \, dV \\
  &= \iint_{D_3} \left[ \int_{x^2+z^2}^4 \sqrt{x^2 + z^2} \, dy \right] dA \\
  &= \iint_{D_3} (4 - x^2 - z^2)\sqrt{x^2 + z^2} \, dA
\end{aligned}
$$

Use polar coordinates in the $xz$-plane with $x=r\cos\theta,\ z=r\sin\theta$ and $0\le r\le2,\ 0\le\theta\le2\pi$. Here the radius measures distance to the $y$-axis.

$$
\begin{aligned}
I &= \int_0^{2\pi} \int_0^2 (4-r^2)\cdot r\cdot r\,dr\,d\theta \\
  &= 2\pi\left[\frac{4r^3}{3}-\frac{r^5}{5}\right]_0^2 = \frac{128\pi}{15}
\end{aligned}
$$

### 2.3 Think Further — How do the bounds change when we change the order of integration?

Fix $z$ in Example 1. The cross section is the triangle $x,y\ge0,\ x+y\le1-z$ with area $(1-z)^2/2$. Thus

$$
\begin{aligned}
\int_0^1\int_0^{1-z}\int_0^{1-z-x} z\,dy\,dx\,dz &= \frac{1}{2}\int_0^1 z(1-z)^2\,dz \\
  &= \frac{1}{24}
\end{aligned}
$$

Integrating 1 in place of $z$ gives the volume $1/6$. The average height is $(1/24)/(1/6)=1/4$, the height of the centroid of a uniform tetrahedron.

---

## 3. §12.6 Triple Integrals in Cylindrical Coordinates

### 3.1 Key Concepts

**Cylindrical Coordinates**

The coordinates $(r,\theta,z)$ combine polar coordinates $(r,\theta)$ in the $xy$-plane with height $z$. The height stays the same in both coordinate systems.

$$
\begin{aligned}
x&=r\cos\theta,\qquad y=r\sin\theta, \\
r^2&=x^2+y^2,\qquad \tan\theta=\frac{y}{x}\quad(x\ne0).
\end{aligned}
$$

**Common Surfaces**

- $r=c$ with $c>0$ describes a circular cylinder about the $z$-axis.

- $\theta=c$ describes a vertical half-plane bounded by the $z$-axis because $r\ge0$. The opposite half-plane has angle $c+\pi$.

- $z=c$ describes a horizontal plane.

- $z=r$ describes the upper cone $z^2=x^2+y^2,\ z\ge0$. Squaring without keeping the sign restriction adds the lower cone.

**Triple Integration**

Use cylindrical coordinates when $x^2+y^2$ occurs in the integrand or the bounds, or when the solid is symmetric about the $z$-axis. The volume element is $dV=r\,dz\,dr\,d\theta$.

Write $U_i(r,\theta)=u_i(r\cos\theta,r\sin\theta)$ for the lower and upper surfaces, with $i=1,2$. Suppose the bounds for $E$ are

$$
\begin{aligned}
\alpha&\le\theta\le\beta,\qquad h_1(\theta)\le r\le h_2(\theta), \\
U_1(r,\theta)&\le z\le U_2(r,\theta).
\end{aligned}
$$

Then the integral becomes

$$
\begin{aligned}
\iiint_E f\,dV &=\int_\alpha^\beta\int_{h_1(\theta)}^{h_2(\theta)}\int_{U_1(r,\theta)}^{U_2(r,\theta)} \\
  &\qquad f(r\cos\theta,r\sin\theta,z)\,r\,dz\,dr\,d\theta.
\end{aligned}
$$

### 3.2 Worked Examples

#### Example 1 · Converting a Cartesian Integral

Evaluate the following integral using cylindrical coordinates.

$$
\int_{-2}^2 \int_{-\sqrt{4-x^2}}^{\sqrt{4-x^2}} \int_{\sqrt{x^2+y^2}}^2 (x^2 + y^2) \, dz \, dy \, dx
$$

**Solution**

The solid $E$ projects onto the disk $x^2 + y^2 \le 4$ in the $xy$-plane. It lies above the cone $z = \sqrt{x^2 + y^2} = r$ and below the plane $z = 2$.

The bounds are

$$
0\le\theta\le2\pi,\qquad 0\le r\le2,\qquad r\le z\le2.
$$

$$
\begin{aligned}
\iiint_E (x^2 + y^2) \, dV &= \int_0^{2\pi} \int_0^2 \int_r^2 r^2 \cdot r \, dz \, dr \, d\theta \\
  &= \int_0^{2\pi} d\theta \int_0^2 r^3(2 - r) \, dr \\
  &= 2\pi \left[ \frac{1}{2}r^4 - \frac{1}{5}r^5 \right]_0^2 \\
  &= 2\pi \left( 8 - \frac{32}{5} \right) = \frac{16\pi}{5}
\end{aligned}
$$

#### Example 2 · Mass with Variable Density

The solid $E$ lies inside the cylinder $x^2 + y^2 = 1$, below the plane $z = 4$, and above the paraboloid $z = 1 - x^2 - y^2$. Its density is proportional to the distance from the $z$-axis, so $\delta = K\sqrt{x^2+y^2} = Kr$. Find the mass $m$ of $E$.

**Solution**

In cylindrical coordinates,

$$
0\le\theta\le2\pi,\qquad 0\le r\le1,\qquad 1-r^2\le z\le4.
$$

$$
\begin{aligned}
m &= \iiint_E K\sqrt{x^2 + y^2} \, dV \\
  &= \int_0^{2\pi} \int_0^1 \int_{1-r^2}^4 (Kr) \cdot r \, dz \, dr \, d\theta \\
  &= K \int_0^{2\pi} d\theta \int_0^1 r^2 [4 - (1 - r^2)] \, dr \\
  &= 2\pi K \int_0^1 (3r^2 + r^4) \, dr \\
  &= 2\pi K \left[ r^3 + \frac{r^5}{5} \right]_0^1 = \frac{12\pi K}{5}
\end{aligned}
$$

### 3.3 Think Further — Why are there two factors of $r$?

In Example 2, one factor comes from the density $\delta=Kr$ and the other from $dV$. Replacing the density by 1 gives the volume $2\pi\int_0^1(3+r^2)r\,dr=7\pi/2$. For $K>0$, the density never exceeds $K$, so the mass cannot exceed $K$ times the volume.

---

## 4. §12.7 Triple Integrals in Spherical Coordinates

### 4.1 Key Concepts

**Spherical Coordinates**

For a point $P$ with spherical coordinates $(\rho,\theta,\phi)$, the radial distance is $\rho=|OP|\ge0$. The azimuthal angle $\theta$ is the same as in cylindrical coordinates. The polar angle $\phi$ is measured from the positive $z$-axis to the ray $OP$.

$$
0\le\theta\le2\pi,\qquad 0\le\phi\le\pi.
$$

$$
\begin{aligned}
x&=\rho\sin\phi\cos\theta,\qquad y=\rho\sin\phi\sin\theta, \\
z&=\rho\cos\phi,\qquad \rho^2=x^2+y^2+z^2.
\end{aligned}
$$

**Common Surfaces**

- $\rho=c$ with $c>0$ is a sphere of radius $c$ centered at the origin.

- $\theta=c$ is a vertical half-plane.

- $\phi=c$ describes one half of a double cone if $0<c<\pi$ and $c\ne\pi/2$. When $c=\pi/2$, it describes the $xy$-plane. At $c=0$ and $c=\pi$ it gives the positive and negative $z$-axis rays, respectively.

**Integration over a Spherical Wedge**

The volume element is $dV=\rho^2\sin\phi\,d\rho\,d\theta\,d\phi$. A spherical wedge $E$ has constant bounds.

$$
a\le\rho\le b,\qquad \alpha\le\theta\le\beta,\qquad c\le\phi\le d.
$$

Let $\widetilde f$ denote the integrand in spherical coordinates.

$$
\begin{aligned}
\widetilde f(\rho,\theta,\phi)&=f(\rho\sin\phi\cos\theta,\rho\sin\phi\sin\theta,\rho\cos\phi), \\
\iiint_E f\,dV&=\int_c^d\int_\alpha^\beta\int_a^b \widetilde f(\rho,\theta,\phi)\,\rho^2\sin\phi\,d\rho\,d\theta\,d\phi.
\end{aligned}
$$

### 4.2 Worked Examples

#### Example 1 · Integration over the Unit Ball

Let $B = \{(x, y, z) \mid x^2 + y^2 + z^2 \le 1\}$ be the unit ball. Evaluate $\iiint_B e^{(x^2 + y^2 + z^2)^{3/2}} \, dV$.

**Solution**

Since $x^2+y^2+z^2=\rho^2$, the exponent becomes $\rho^3$. The bounds are

$$
0\le\rho\le1,\qquad 0\le\theta\le2\pi,\qquad 0\le\phi\le\pi.
$$

The integral separates into three factors. Use $u=\rho^3$ for the radial integral.

$$
\begin{aligned}
\iiint_B e^{(x^2+y^2+z^2)^{3/2}} \, dV &= \int_0^\pi \int_0^{2\pi} \int_0^1 e^{(\rho^2)^{3/2}} \rho^2\sin\phi \, d\rho \, d\theta \, d\phi \\
  &= \left( \int_0^\pi \sin\phi \, d\phi \right) \left( \int_0^{2\pi} d\theta \right) \left( \int_0^1 \rho^2 e^{\rho^3} \, d\rho \right) \\
  &= [-\cos\phi]_0^\pi (2\pi) \left[ \frac{1}{3}e^{\rho^3} \right]_0^1 \\
  &= \frac{4\pi}{3}(e - 1)
\end{aligned}
$$

#### Example 2 · Volume between a Cone and a Sphere

Use spherical coordinates to find the volume of the solid $E$ above the cone $z = \sqrt{x^2 + y^2}$ and inside the sphere $x^2 + y^2 + z^2 = z$.

**Solution**

The sphere satisfies $\rho^2=\rho\cos\phi$, so $\rho=0$ or $\rho=\cos\phi$. The second solution gives the outer endpoint of each ray.

Away from the origin, the cone $z=\sqrt{x^2+y^2}$ satisfies $\rho\cos\phi=\rho\sin\phi$, so $\phi=\pi/4$. The solid above the cone has bounds

$$
0\le\theta\le2\pi,\qquad 0\le\phi\le\frac{\pi}{4},\qquad 0\le\rho\le\cos\phi.
$$

$$
\begin{aligned}
V(E) &= \int_0^{2\pi} \int_0^{\pi/4} \int_0^{\cos\phi} \rho^2\sin\phi \, d\rho \, d\phi \, d\theta \\
  &= \int_0^{2\pi} d\theta \int_0^{\pi/4} \sin\phi \left[ \frac{\rho^3}{3} \right]_0^{\cos\phi} d\phi \\
  &= \frac{2\pi}{3} \int_0^{\pi/4} \sin\phi \cos^3\phi \, d\phi \\
  &= \frac{2\pi}{3} \left[ -\frac{\cos^4\phi}{4} \right]_0^{\pi/4} \\
  &= \frac{2\pi}{3} \left( -\frac{1}{16} + \frac{1}{4} \right) = \frac{\pi}{8}
\end{aligned}
$$

### 4.3 Think Further — Why are the angles $\phi$ smaller above the cone?

Since $r=\rho\sin\phi$ and $z=\rho\cos\phi$, the inequality $z\ge r$ gives $\cos\phi\ge\sin\phi$ away from the origin. The region includes part of the positive $z$-axis, so choose $0\le\phi\le\pi/4$.

The sphere in Example 2 has equation $x^2+y^2+(z-1/2)^2=1/4$. Its center does not coincide with the origin, so the outer radius $\rho=\cos\phi$ depends on the angle. The three edge lengths of a small volume element are $d\rho$, $\rho\,d\phi$, and $\rho\sin\phi\,d\theta$. The last comes from a circle of latitude with radius $r$.

---

## 5. §13.1 Vector Fields

### 5.1 Key Concepts

**Vector Field**

A vector field assigns a vector to each point of its domain. In the plane, each point $(x,y)\in D\subseteq\mathbb{R}^2$ is assigned a two-dimensional vector.

$$
\mathbf{F}(x,y)=P(x,y)\mathbf{i}+Q(x,y)\mathbf{j}.
$$

In space, each point $(x,y,z)\in E\subseteq\mathbb{R}^3$ is assigned a three-dimensional vector.

$$
\mathbf{F}(x,y,z)=P\mathbf{i}+Q\mathbf{j}+R\mathbf{k}.
$$

A vector field is continuous if and only if each component function is continuous.

**Gradient Vector Field**

The gradient of a differentiable scalar function $f$ defines a vector field. In three dimensions,

$$
\nabla f(x, y, z) = f_x \mathbf{i} + f_y \mathbf{j} + f_z \mathbf{k}
$$

**Conservative Vector Field**

A field $\mathbf{F}$ is **conservative** if $\mathbf{F}=\nabla f$ for some scalar function $f$, called a **potential function** for the field.

For example, the gravitational field below is conservative for $\mathbf{x}\ne\mathbf{0}$. The function on the right is a potential.

$$
\mathbf{F}(\mathbf{x})=-\frac{mMG}{\|\mathbf{x}\|^3}\mathbf{x},\qquad f(x,y,z)=\frac{mMG}{\sqrt{x^2+y^2+z^2}}.
$$

### 5.2 Worked Example

#### Example 1 · Finding a Gradient

For $f(x, y) = x^2y - y^3$, find $\nabla f$.

**Solution**

$$
\begin{aligned}
\nabla f(x, y) &= \frac{\partial f}{\partial x}\mathbf{i} + \frac{\partial f}{\partial y}\mathbf{j} \\
  &= 2xy\mathbf{i} + (x^2 - 3y^2)\mathbf{j}
\end{aligned}
$$

Where the gradient is nonzero, it is perpendicular to the level curve. If successive contour values differ by a fixed small amount, closer spacing generally indicates a larger gradient magnitude.

### 5.3 Think Further — Why is the gradient perpendicular to a level curve?

Along a level curve, $f(\mathbf{r}(t))$ is constant. The chain rule gives $\nabla f\cdot\mathbf{r}'(t)=0$. At $(1,1)$ in Example 1, the gradient is $\langle 2,-2\rangle$, so $\langle 1,1\rangle$ is a tangent direction. If the gradient vanishes, this equation alone cannot determine the tangent direction.

---

## 6. §13.2 Line Integrals

### 6.1 Key Concepts

**Line Integrals with Respect to Arc Length**

Let $C$ be a smooth curve with parametrization

$$
\mathbf{r}(t)=\langle x(t),y(t),z(t)\rangle,\qquad a\le t\le b.
$$

The arc length element $ds=\|\mathbf{r}'(t)\|\,dt$ uses the speed. Thus

$$
\begin{aligned}
\int_C f\,ds&=\int_a^b f(\mathbf{r}(t))\,\|\mathbf{r}'(t)\|\,dt \\
  &=\int_a^b f(x(t),y(t),z(t))\sqrt{x'(t)^2+y'(t)^2+z'(t)^2}\,dt.
\end{aligned}
$$

If $C=C_1\cup\cdots\cup C_n$ is piecewise smooth, add the integrals over its smooth pieces.

**Line Integrals with Respect to Coordinates**

Write the components $P,Q,R$ as functions of the parameter, with $P(t)=P(\mathbf{r}(t))$, and similarly for the other components.

$$
\int_C (P\,dx+Q\,dy+R\,dz)=\int_a^b [P(t)x'(t)+Q(t)y'(t)+R(t)z'(t)]\,dt.
$$

The line segment from $\mathbf{r}_0$ to $\mathbf{r}_1$ has parametrization

$$
\mathbf{r}(t)=(1-t)\mathbf{r}_0+t\mathbf{r}_1,\qquad 0\le t\le1.
$$

**Orientation**

Reversing the direction of traversal preserves arc length and reverses the signs of coordinate integrals and work.

$$
\begin{aligned}
\int_{-C} f\,ds&=\int_C f\,ds,\qquad \int_{-C} f\,dx=-\int_C f\,dx, \\
\int_{-C}\mathbf{F}\cdot d\mathbf{r}&=-\int_C\mathbf{F}\cdot d\mathbf{r}.
\end{aligned}
$$

**Work Done by a Vector Field**

Let $\mathbf{F}=\langle P,Q,R\rangle$ and let $\mathbf{T}$ be the unit tangent in the direction of motion. The work done by the field is

$$
\begin{aligned}
\int_C \mathbf{F}\cdot d\mathbf{r} &= \int_a^b\mathbf{F}(\mathbf{r}(t))\cdot\mathbf{r}'(t)\,dt \\
  &= \int_C \mathbf{F}\cdot\mathbf{T}\,ds = \int_C(P\,dx+Q\,dy+R\,dz)
\end{aligned}
$$

### 6.2 Worked Examples

#### Example 1 · An Arc Length Integral

Let $C$ be the upper half of the unit circle $x^2 + y^2 = 1$, where $y \ge 0$. Evaluate $\int_C (2 + x^2 y) \, ds$.

**Solution**

Parametrize $C$ by $x = \cos t, \; y = \sin t \; (0 \le t \le \pi)$. Then $ds = \sqrt{(-\sin t)^2 + (\cos t)^2} \, dt = dt$.

$$
\begin{aligned}
\int_C (2 + x^2 y) \, ds &= \int_0^\pi (2 + \cos^2 t \sin t) \, dt \\
  &= \left[ 2t - \frac{\cos^3 t}{3} \right]_0^\pi = 2\pi + \frac{2}{3}
\end{aligned}
$$

#### Example 2 · Work along a Space Curve

Given $\mathbf{F}(x, y, z) = xy\mathbf{i} + yz\mathbf{j} + zx\mathbf{k}$ and the curve $C$ parametrized by $\mathbf{r}(t) = t\mathbf{i} + t^2\mathbf{j} + t^3\mathbf{k} \; (0 \le t \le 1)$, evaluate $\int_C \mathbf{F} \cdot d\mathbf{r}$.

**Solution**

The velocity is $\mathbf{r}'(t) = \mathbf{i} + 2t\mathbf{j} + 3t^2\mathbf{k}$, and the field along the curve is $\mathbf{F}(\mathbf{r}(t)) = t^3\mathbf{i} + t^5\mathbf{j} + t^4\mathbf{k}$.

$$
\begin{aligned}
\int_C \mathbf{F} \cdot d\mathbf{r} &= \int_0^1 \mathbf{F}(\mathbf{r}(t)) \cdot \mathbf{r}'(t) \, dt \\
  &= \int_0^1 (t^3 + 2t^6 + 3t^6) \, dt \\
  &= \int_0^1 (t^3 + 5t^6) \, dt \\
  &= \left[ \frac{t^4}{4} + \frac{5t^7}{7} \right]_0^1 = \frac{27}{28}
\end{aligned}
$$

### 6.3 Think Further — What happens if we reverse direction on a circle?

Travel once counterclockwise around the unit circle with $\mathbf{r}(t)=(\cos t,\sin t)$. For $\mathbf{F}=(-y,x)$, we have $\mathbf{F}(\mathbf{r}(t))=\mathbf{r}'(t)$. Both length and work equal $2\pi$. Traveling clockwise preserves speed and reverses the tangent, so the length is $2\pi$ and the work is $-2\pi$.

---

## 7. §13.3 The Fundamental Theorem for Line Integrals

### 7.1 Key Concepts

**Fundamental Theorem for Line Integrals**

Suppose $C$ is a piecewise smooth curve parametrized by $\mathbf{r}(t)$ for $a\le t\le b$. If $\nabla f$ is continuous along the curve, then

$$
\int_C \nabla f \cdot d\mathbf{r} = f(\mathbf{r}(b)) - f(\mathbf{r}(a))
$$

**Path Independence**

A line integral $\int_C\mathbf{F}\cdot d\mathbf{r}$ is path independent in $D$ if its value depends only on the endpoints. This is equivalent to having zero integral around every closed path in the domain.

$$
\oint_C\mathbf{F}\cdot d\mathbf{r}=0.
$$

If $D$ is open and connected and $\mathbf{F}$ is continuous, path independence is equivalent to the existence of a potential $f$ with $\mathbf{F}=\nabla f$.

**Test for a Conservative Field in the Plane**

For a $C^1$ field $\mathbf{F}=P\mathbf{i}+Q\mathbf{j}$, a necessary condition for the field to be conservative is

$$
P_y=Q_x,\qquad \frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x}.
$$

The converse holds on an **open, simply connected domain**. Every closed curve in such a domain can be contracted to a point without leaving the domain.

**Conservation of Energy**

Suppose only conservative forces act. Write $\mathbf{F}=-\nabla U$, where $U$ is potential energy and $K=\tfrac{1}{2}m\|\mathbf{v}\|^2$ is kinetic energy. Then

$$
U(A)+K(A)=U(B)+K(B).
$$

### 7.2 Worked Examples

#### Example 1 · Finding a Potential and Evaluating Work

For $\mathbf{F}(x, y) = (3 + 2xy)\mathbf{i} + (x^2 - 3y^2)\mathbf{j}$, (a) find $f$ such that $\mathbf{F} = \nabla f$ and (b) evaluate $\int_C \mathbf{F} \cdot d\mathbf{r}$ along $C\colon \mathbf{r}(t) = e^t\sin t \mathbf{i} + e^t\cos t \mathbf{j} \; (0 \le t \le \pi)$.

**Solution**

**(a)** Since $P_y = 2x = Q_x$ and $\mathbb{R}^2$ is open and simply connected, $\mathbf{F}$ is conservative.

Integrate $f_x = 3 + 2xy$ with respect to $x$ to obtain $f(x, y) = 3x + x^2 y + g(y)$.

Differentiate with respect to $y$ and compare with the second component.

$$
\begin{aligned}
f_y&=x^2+g'(y)=x^2-3y^2, \\
g'(y)&=-3y^2,\qquad g(y)=-y^3+K, \\
f(x,y)&=3x+x^2y-y^3+K.
\end{aligned}
$$

**(b)** The endpoints are $\mathbf{r}(0)=(0,1)$ and $\mathbf{r}(\pi)=(0,-e^\pi)$. Choose $K=0$ and apply the fundamental theorem for line integrals.

$$
\begin{aligned}
\int_C \mathbf{F} \cdot d\mathbf{r} &= f(0, -e^\pi) - f(0, 1) = e^{3\pi} - (-1) \\
  &= e^{3\pi} + 1
\end{aligned}
$$

#### Example 2 · A Potential in Three Dimensions

For $\mathbf{F}(x, y, z) = y^2\mathbf{i} + (2xy + e^{3z})\mathbf{j} + 3ye^{3z}\mathbf{k}$, find $f$ such that $\nabla f = \mathbf{F}$.

**Solution**

Integrating the first component gives $f_x=y^2\implies f(x,y,z)=xy^2+g(y,z)$.

Compare the partial derivatives with the remaining components in turn.

$$
\begin{aligned}
f_y&=2xy+g_y(y,z)=2xy+e^{3z}, \\
g_y(y,z)&=e^{3z},\qquad g(y,z)=ye^{3z}+h(z), \\
f_z&=3ye^{3z}+h'(z)=3ye^{3z}, \\
h'(z)&=0,\qquad h(z)=K.
\end{aligned}
$$

Thus $f(x, y, z) = xy^2 + ye^{3z} + K$.

### 7.3 Think Further — Why is the constant of integration a function $g(y,z)$?

Differentiating with respect to $x$ eliminates every function of $y,z$ alone. In Example 2, adding only a numerical constant would lose the term $ye^{3z}$. Check the result by recovering all three components through differentiation.

> **Caution.** In mathematics we write $\mathbf{F}=\nabla f$, whereas in mechanics $\mathbf{F}=-\nabla U$. Hence $f=-U+C$, and the work done by the force equals $f(B)-f(A)=U(A)-U(B)$.

---

## 8. §13.4 Green’s Theorem

### 8.1 Key Concepts

**Positive Orientation**

Traverse the boundary $C$ so that the region $D$ stays on your left. For a single simple closed curve, this means traveling counterclockwise.

**Green’s Theorem**

Suppose $C$ is a positively oriented, piecewise smooth, simple closed curve enclosing $D$. If $P$ and $Q$ have continuous first partial derivatives on an open set containing the region and its boundary, then

$$
\oint_C(P\,dx+Q\,dy)=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)dA.
$$

**Area Formulas**

Choose $P$ and $Q$ so that $Q_x-P_y=1$. Three useful choices give

$$
A(D)=\oint_C x\,dy=-\oint_C y\,dx=\frac{1}{2}\oint_C(x\,dy-y\,dx).
$$

> **Caution.** For a region with holes, traverse the outer boundary $C_1$ counterclockwise and each inner boundary $C_2$ clockwise. This keeps the region on the left along every boundary component.

### 8.2 Worked Examples

#### Example 1 · Circulation around a Circle

Let $C$ be the positively oriented circle $x^2+y^2=9$. Evaluate

$$
\oint_C\left[(3y-e^{\sin x})\,dx+(7x+\sqrt{y^4+1})\,dy\right].
$$

**Solution**

For $P = 3y - e^{\sin x}, \; Q = 7x + \sqrt{y^4 + 1}$, we have $Q_x = 7, \; P_y = 3$.

Apply Green’s theorem to the disk $D$ of radius 3.

$$
\oint_C(P\,dx+Q\,dy)=\iint_D(7-3)\,dA=4A(D)=4\pi(3)^2=36\pi
$$

#### Example 2 · A Region with a Hole

Let $\mathbf{F}(x, y) = \frac{-y\mathbf{i} + x\mathbf{j}}{x^2 + y^2}$. Show that every positively oriented, piecewise smooth, simple closed curve $C$ enclosing the origin without passing through it satisfies $\oint_C \mathbf{F} \cdot d\mathbf{r} = 2\pi$.

**Solution**

The field $\mathbf{F}$ is undefined at the origin. Inside $C$, choose a small counterclockwise circle $C'$ of radius $a$ centered at the origin. The region $D$ between $C$ and $C'$ has oriented boundary $\partial D = C \cup (-C')$.

Throughout $D$, we have $Q_x=(y^2-x^2)/(x^2+y^2)^2=P_y$. Green’s theorem gives

$$
\begin{aligned}
\int_C \mathbf{F}\cdot d\mathbf{r}+\int_{-C'}\mathbf{F}\cdot d\mathbf{r}&=\iint_D (Q_x-P_y)\,dA=0, \\
\int_C\mathbf{F}\cdot d\mathbf{r}&=\int_{C'}\mathbf{F}\cdot d\mathbf{r}.
\end{aligned}
$$

Parametrize the small circle by $\mathbf{r}(t)=a\cos t\,\mathbf{i}+a\sin t\,\mathbf{j}$ for $0\le t\le2\pi$. Then

$$
\begin{aligned}
\int_{C'} \mathbf{F} \cdot d\mathbf{r} &= \int_0^{2\pi} \frac{(-a\sin t)(-a\sin t) + (a\cos t)(a\cos t)}{a^2} \, dt \\
  &= \int_0^{2\pi} 1 \, dt = 2\pi
\end{aligned}
$$

### 8.3 Think Further — Does a hole rule out a conservative field?

On the plane with the origin removed, the field in Example 2 has circulation $2\pi$ around a counterclockwise circle enclosing the origin, so it is not conservative. On the same domain, $\mathbf{G}=(x,y)/(x^2+y^2)$ is the gradient of $\frac{1}{2}\ln(x^2+y^2)$ and therefore is conservative. With a hole in the domain, $P_y=Q_x$ alone is inconclusive.

**Sign of the flux.** For a positively oriented boundary, the outward side is on the right. Rotate the tangent displacement $(dx,dy)$ clockwise by $90^\circ$ to get $\mathbf{n}\,ds=(dy,-dx)$. The outward flux is $\oint_C(P\,dy-Q\,dx)$.

---

## 9. §13.5 Curl and Divergence

### 9.1 Key Concepts

**The Del Operator**

$$
\nabla=\mathbf{i}\frac{\partial}{\partial x}+\mathbf{j}\frac{\partial}{\partial y}+\mathbf{k}\frac{\partial}{\partial z}.
$$

**Curl**

The curl of $\mathbf{F}=\langle P,Q,R\rangle$ is a **vector field**. Write $\partial_x=\partial/\partial x$, and similarly for the other derivatives.

$$
\begin{aligned}
\operatorname{curl}\mathbf{F}&=\nabla\times\mathbf{F}=\begin{vmatrix}\mathbf{i}&\mathbf{j}&\mathbf{k}\\ \partial_x&\partial_y&\partial_z\\P&Q&R\end{vmatrix} \\
  &=(R_y-Q_z)\mathbf{i}+(P_z-R_x)\mathbf{j}+(Q_x-P_y)\mathbf{k}.
\end{aligned}
$$

If $f$ has continuous second partial derivatives, then $\operatorname{curl}(\nabla f)=\mathbf{0}$. A field with $\operatorname{curl}\mathbf{F}=\mathbf{0}$ is **irrotational**.

**Conservative field test.** On an open, simply connected domain in $\mathbb{R}^3$, including all of $\mathbb{R}^3$, a $C^1$ field is conservative if and only if its curl vanishes everywhere.

**Divergence**

The divergence is a **scalar field**.

$$
\begin{aligned}
\operatorname{div} \mathbf{F} &= \nabla \cdot \mathbf{F} \\
  &= \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}
\end{aligned}
$$

If the components of $\mathbf{F}$ have continuous second partial derivatives, then $\operatorname{div}(\operatorname{curl}\mathbf{F})=0$. A velocity field with $\operatorname{div}\mathbf{F}=0$ describes incompressible flow.

**Laplace Operator**

$$
\begin{aligned}
\nabla^2 f &= \operatorname{div}(\nabla f) \\
  &= \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2}
\end{aligned}
$$

**Vector Forms of Green’s Theorem**

For a planar field $\mathbf{F}=\langle P,Q\rangle$, use $\langle P,Q,0\rangle$ to compute the curl. With $C=\partial D$ positively oriented and $\mathbf{n}$ the outward unit normal, the tangential and normal forms are

$$
\begin{aligned}
\oint_C\mathbf{F}\cdot d\mathbf{r}&=\iint_D(\operatorname{curl}\mathbf{F})\cdot\mathbf{k}\,dA, \\
\oint_C\mathbf{F}\cdot\mathbf{n}\,ds&=\iint_D\operatorname{div}\mathbf{F}\,dA.
\end{aligned}
$$

### 9.2 Worked Examples

#### Example 1 · Using Curl to Test for a Conservative Field

Show that $\mathbf{F}(x, y, z) = y^2 z^3 \mathbf{i} + 2xyz^3 \mathbf{j} + 3xy^2 z^2 \mathbf{k}$ is conservative and find a potential $f$.

**Solution**

$$
\begin{aligned}
\operatorname{curl}\mathbf{F} &=\begin{vmatrix}\mathbf{i}&\mathbf{j}&\mathbf{k}\\\partial_x&\partial_y&\partial_z\\y^2z^3&2xyz^3&3xy^2z^2\end{vmatrix} \\
  &=(6xyz^2-6xyz^2)\mathbf{i}-(3y^2z^2-3y^2z^2)\mathbf{j} \\
  &\quad +(2yz^3-2yz^3)\mathbf{k}=\mathbf{0}.
\end{aligned}
$$

The domain is all of $\mathbb{R}^3$ and $\operatorname{curl} \mathbf{F} = \mathbf{0}$, so the field is conservative.

Integrate the first component and compare the other two partial derivatives.

$$
\begin{aligned}
f_x&=y^2z^3,\qquad f=xy^2z^3+g(y,z), \\
f_y&=2xyz^3+g_y=2xyz^3,\qquad g_y=0,\quad g(y,z)=h(z), \\
f_z&=3xy^2z^2+h'(z)=3xy^2z^2,\qquad h'(z)=0, \\
f(x,y,z)&=xy^2z^3+K.
\end{aligned}
$$

#### Example 2 · Can This Field Be a Curl?

For $\mathbf{F}(x,y,z)=xz\mathbf{i}+xyz\mathbf{j}-y^2\mathbf{k}$, compute $\operatorname{div}\mathbf{F}$. Show that no twice continuously differentiable field $\mathbf{G}$ can satisfy $\mathbf{F}=\operatorname{curl}\mathbf{G}$.

**Solution**

$$
\begin{aligned}
\operatorname{div} \mathbf{F} &= \frac{\partial}{\partial x}(xz) + \frac{\partial}{\partial y}(xyz) + \frac{\partial}{\partial z}(-y^2) \\
  &= z(1+x) \not\equiv 0
\end{aligned}
$$

If $\mathbf{F} = \operatorname{curl} \mathbf{G}$, then $\operatorname{div} \mathbf{F} = \operatorname{div}(\operatorname{curl} \mathbf{G}) = 0$, a contradiction. Thus no such $\mathbf{G}$ exists.

### 9.3 Think Further — Are curl and divergence independent?

In the plane, $\mathbf{F}=(-y,x)$ has zero divergence and a curl with $z$-component 2. The field $\mathbf{G}=(x,y)$ has divergence 2 and zero curl. On the unit circle, the first field is tangent and the second points outward. In Example 2, $z(1+x)$ vanishes at some points but equals 1 at $(0,0,1)$, so it is not identically zero.

---

## 10. §13.6 Parametric Surfaces and Their Areas

### 10.1 Key Concepts

**Parametric Surface**

A parametric surface $S$ is the image of a region $D\subseteq\mathbb{R}^2$ under a vector-valued function

$$
\mathbf{r}(u,v)=x(u,v)\mathbf{i}+y(u,v)\mathbf{j}+z(u,v)\mathbf{k}.
$$

**Common Parametrizations**

**Plane.** Use a point $\mathbf{r}_0$ on the plane and two nonparallel direction vectors $\mathbf{a},\mathbf{b}$.

$$
\mathbf{r}(u,v)=\mathbf{r}_0+u\mathbf{a}+v\mathbf{b}.
$$

**Sphere.** For $x^2+y^2+z^2=a^2$ take $0\le\phi\le\pi$ and $0\le\theta\le2\pi$.

$$
\mathbf{r}(\phi,\theta)=\langle a\sin\phi\cos\theta,a\sin\phi\sin\theta,a\cos\phi\rangle.
$$

**Cylinder.** For $x^2+y^2=a^2$ take $0\le\theta\le2\pi$ and let the height vary.

$$
\mathbf{r}(\theta,z)=\langle a\cos\theta,a\sin\theta,z\rangle.
$$

**Graph.** For $z=f(x,y)$, use the coordinates in the base plane as parameters.

$$
\mathbf{r}(x,y)=\langle x,y,f(x,y)\rangle.
$$

**Surface of revolution.** Rotate $y=f(x)$ about the $x$-axis through $0\le\theta\le2\pi$.

$$
\mathbf{r}(x,\theta)=\langle x,f(x)\cos\theta,f(x)\sin\theta\rangle.
$$

**Tangent Plane**

For a $C^1$ parametrization, $\mathbf{r}_u$ and $\mathbf{r}_v$ are tangent vectors to the coordinate curves. If $\mathbf{r}_u\times\mathbf{r}_v\ne\mathbf{0}$, the surface patch is smooth at that point, and the cross product is normal to the tangent plane.

**Surface Area**

For a parametrization that covers the surface once except on a set of area zero,

$$
A(S)=\iint_D\|\mathbf{r}_u\times\mathbf{r}_v\|\,dA.
$$

For the graph $z=f(x,y)$, this becomes

$$
A(S)=\iint_D\sqrt{1+\left(\frac{\partial z}{\partial x}\right)^2+\left(\frac{\partial z}{\partial y}\right)^2}\,dA.
$$

### 10.2 Worked Examples

#### Example 1 · A Tangent Plane to a Parametric Surface

Find the tangent plane to the surface $x = u^2, \; y = v^2, \; z = u + 2v$ at $(1, 1, 3)$.

**Solution**

The tangent vectors are $\mathbf{r}_u=2u\mathbf{i}+\mathbf{k},\ \mathbf{r}_v=2v\mathbf{j}+2\mathbf{k}$, so

$$
\begin{aligned}
\mathbf{r}_u \times \mathbf{r}_v &= \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ 2u & 0 & 1 \\ 0 & 2v & 2 \end{vmatrix} \\
  &= -2v\mathbf{i} - 4u\mathbf{j} + 4uv\mathbf{k}
\end{aligned}
$$

The point $(1, 1, 3)$ corresponds to $u = 1, \; v = 1$, giving the normal $\langle -2, -4, 4 \rangle$.

The tangent plane therefore has equation

$$
\begin{aligned}
-2(x-1)-4(y-1)+4(z-3)&=0, \\
x+2y-2z+3&=0.
\end{aligned}
$$

#### Example 2 · Area of a Paraboloid

Find the area of the portion of the paraboloid $z = x^2 + y^2$ below the plane $z = 9$.

**Solution**

The projection $D$ is the disk $x^2 + y^2 \le 9$, and $z_x = 2x, \; z_y = 2y$.

$$
\begin{aligned}
A &= \iint_D \sqrt{1 + (2x)^2 + (2y)^2} \, dA \\
  &= \int_0^{2\pi} \int_0^3 \sqrt{1 + 4r^2} \, r \, dr \, d\theta \\
  &= 2\pi \left[ \frac{1}{8} \cdot \frac{2}{3} (1 + 4r^2)^{3/2} \right]_0^3 \\
  &= \frac{\pi}{6} (37\sqrt{37} - 1)
\end{aligned}
$$

### 10.3 Think Further — Does a zero cross product imply a sharp point?

At the poles of a sphere, $\mathbf{r}_\theta=\mathbf{0}$, yet the sphere is smooth. Near the north pole, use $z=\sqrt{a^2-x^2-y^2}$ to obtain the tangent plane $z=a$. When computing area, choose bounds that cover the surface once except on sets of area zero, such as boundary curves.

---

## 11. §13.7 Surface Integrals

### 11.1 Key Concepts

**Surface Integrals of Scalar Functions**

For a parametrized surface $\mathbf{r}(u,v)$ over $D$, weight the area element by the function value.

$$
\iint_S f(x,y,z)\,dS=\iint_D f(\mathbf{r}(u,v))\,\|\mathbf{r}_u\times\mathbf{r}_v\|\,dA.
$$

For the graph $z=g(x,y)$, this gives

$$
\iint_S f(x,y,z)\,dS=\iint_D f(x,y,g(x,y))\sqrt{1+g_x^2+g_y^2}\,dA.
$$

**Oriented Surface**

A surface is **orientable** if it admits a continuous unit normal field. Choosing such a field gives the surface an orientation. The Möbius strip is nonorientable.

A regular parametrization induces the unit normal

$$
\mathbf{n}=\frac{\mathbf{r}_u\times\mathbf{r}_v}{\|\mathbf{r}_u\times\mathbf{r}_v\|}.
$$

For the closed boundary of a solid, the positive normal points **outward**.

**Flux Integral**

The flux of $\mathbf{F}$ through an oriented surface is the integral of its normal component. For the normal chosen above,

$$
\begin{aligned}
\iint_S\mathbf{F}\cdot d\mathbf{S} &= \iint_S\mathbf{F}\cdot\mathbf{n}\,dS \\
  &= \iint_D\mathbf{F}(\mathbf{r}(u,v))\cdot(\mathbf{r}_u\times\mathbf{r}_v)\,dA
\end{aligned}
$$

For an upward-oriented graph $z=g(x,y)$, evaluate $P,Q,R$ at $(x,y,g(x,y))$.

$$
\iint_S\mathbf{F}\cdot d\mathbf{S}=\iint_D(-Pg_x-Qg_y+R)\,dA.
$$

> **Caution.** For a downward orientation, multiply the flux by $-1$. Reversing the orientation leaves a scalar surface integral unchanged.

### 11.2 Worked Examples

#### Example 1 · A Scalar Integral over the Unit Sphere

For the unit sphere $S\colon x^2 + y^2 + z^2 = 1$, evaluate $\iint_S x^2 \, dS$.

**Solution**

Use $\mathbf{r}(\phi,\theta)=\langle\sin\phi\cos\theta,\sin\phi\sin\theta,\cos\phi\rangle$, which gives $\|\mathbf{r}_\phi\times\mathbf{r}_\theta\|=\sin\phi$.

$$
\begin{aligned}
\iint_S x^2 \, dS &= \int_0^{2\pi} \int_0^\pi (\sin\phi\cos\theta)^2 \sin\phi \, d\phi \, d\theta \\
  &= \left( \int_0^{2\pi} \cos^2\theta \, d\theta \right) \left( \int_0^\pi \sin^3\phi \, d\phi \right) \\
  &= \pi \cdot \left[ -\cos\phi + \frac{1}{3}\cos^3\phi \right]_0^\pi \\
  &= \pi \cdot \frac{4}{3} = \frac{4\pi}{3}
\end{aligned}
$$

#### Example 2 · Outward Flux through a Closed Surface

For $\mathbf{F}(x, y, z) = y\mathbf{i} + x\mathbf{j} + z\mathbf{k}$, let $S$ be the outward-oriented boundary of the solid enclosed by the paraboloid $z = 1 - x^2 - y^2$ and the plane $z = 0$. Find $\iint_S \mathbf{F} \cdot d\mathbf{S}$.

**Solution**

Split $S=S_1\cup S_2$ into the curved top $S_1$ and the base disk $S_2$.

**Curved top.** On $S_1$, the normal points upward. We have $g(x,y)=1-x^2-y^2$ with $g_x=-2x,\ g_y=-2y$, and the projection is $D=\{(x,y)\mid x^2+y^2\le1\}$.

$$
\begin{aligned}
\iint_{S_1} \mathbf{F} \cdot d\mathbf{S} &= \iint_D [-y(-2x) - x(-2y) + (1 - x^2 - y^2)] \, dA \\
  &= \iint_D (1 + 4xy - x^2 - y^2) \, dA \\
  &= \int_0^{2\pi} \int_0^1 (1 + 4r^2\cos\theta\sin\theta - r^2) \, r \, dr \, d\theta \\
  &= \int_0^{2\pi} \left( \frac{1}{4} + \cos\theta\sin\theta \right) d\theta \\
  &= \frac{\pi}{2}
\end{aligned}
$$

**Base disk.** On $S_2$ the normal is $\mathbf{n}=-\mathbf{k}$ and $z=0$, so

$$
\begin{aligned}
\iint_{S_2}\mathbf{F}\cdot(-\mathbf{k})\,dS &= \iint_D(-z)\,dA = 0
\end{aligned}
$$

The total outward flux is $\frac{\pi}{2} + 0 = \frac{\pi}{2}$.

### 11.3 Think Further — Why does the square root disappear from the flux formula?

For an upward-oriented graph, let $\mathbf{N}=(-g_x,-g_y,1)$. Since $\mathbf{n}=\mathbf{N}/\|\mathbf{N}\|$ and $dS=\|\mathbf{N}\|dA$, we get $\mathbf{n}\,dS=\mathbf{N}\,dA$. Multiplying by the square root again would count the area factor twice. Substitute $z=g(x,y)$ into all three components $P,Q,R$.

**Check on Example 1.** By symmetry the integrals of $x^2,y^2,z^2$ are equal. Their sum is the surface area $4\pi$ of the unit sphere, so each equals $4\pi/3$.

---

## 12. §13.8 Stokes’ Theorem

### 12.1 Key Concepts

**Stokes’ Theorem**

Let $S$ be an oriented, piecewise smooth surface with positively oriented boundary $C=\partial S$. Suppose $\mathbf{F}$ has continuous first partial derivatives on an open set containing the surface. Then

$$
\oint_C\mathbf{F}\cdot d\mathbf{r}=\iint_S(\nabla\times\mathbf{F})\cdot d\mathbf{S}.
$$

**Right-hand rule.** Walk along the boundary with your head pointing in the direction of $\mathbf{n}$. The positive direction keeps the surface on your left.

For a region in the $xy$-plane with $\mathbf{n}=\mathbf{k}$, Stokes’ theorem reduces to the tangential form of Green’s theorem.

**Surfaces with the Same Oriented Boundary**

If $S_1$ and $S_2$ induce the same orientation on their common boundary $C$ and the hypotheses hold for both surfaces, then

$$
\begin{aligned}
\iint_{S_1}(\nabla\times\mathbf{F})\cdot d\mathbf{S} &= \oint_C\mathbf{F}\cdot d\mathbf{r} \\
  &= \iint_{S_2}(\nabla\times\mathbf{F})\cdot d\mathbf{S}
\end{aligned}
$$

**Circulation**

For a fluid velocity field $\mathbf{v}$, the circulation around a closed curve is $\oint_C\mathbf{v}\cdot d\mathbf{r}$. At $P_0$, the normal component $(\nabla\times\mathbf{v})(P_0)\cdot\mathbf{n}(P_0)$ is the limiting circulation per unit area as a small loop shrinks to the point in the tangent plane.

### 12.2 Worked Examples

#### Example 1 · Converting a Line Integral to a Surface Integral

Let $\mathbf{F}(x, y, z) = -y^2\mathbf{i} + x\mathbf{j} + z^2\mathbf{k}$. The curve $C$ is the intersection of the plane $y + z = 2$ and the cylinder $x^2 + y^2 = 1$, oriented counterclockwise as viewed from above. Evaluate $\int_C \mathbf{F} \cdot d\mathbf{r}$.

**Solution**

We have $\operatorname{curl} \mathbf{F} = (1 + 2y)\mathbf{k}$. Choose the upward-oriented elliptical region $S$ in the plane $z = 2 - y$ bounded by $C$. Its projection $D$ is the unit disk $x^2 + y^2 \le 1$.

The upward vector area element is $d\mathbf{S}=\langle 0,1,1\rangle\,dA$. Taking the dot product leaves only the vertical component of the curl.

$$
\begin{aligned}
\int_C \mathbf{F} \cdot d\mathbf{r} &= \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} \\
  &= \iint_D (1 + 2y) \, dA \\
  &= \int_0^{2\pi} \int_0^1 (1 + 2r\sin\theta) \, r \, dr \, d\theta \\
  &= \int_0^{2\pi} \left( \frac{1}{2} + \frac{2}{3}\sin\theta \right) d\theta = \pi
\end{aligned}
$$

#### Example 2 · Converting a Surface Integral to a Line Integral

Let $\mathbf{F}(x, y, z) = xz\mathbf{i} + yz\mathbf{j} + xy\mathbf{k}$. The upward-oriented surface $S$ is the part of the sphere $x^2 + y^2 + z^2 = 4$ inside the cylinder $x^2 + y^2 = 1$ and above the $xy$-plane. Evaluate $\iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S}$.

**Solution**

The boundary $C$ is the circle $x^2 + y^2 = 1, \; z = \sqrt{3}$. Parametrize it counterclockwise as viewed from above by $\mathbf{r}(t) = \cos t\mathbf{i} + \sin t\mathbf{j} + \sqrt{3}\mathbf{k} \; (0 \le t \le 2\pi)$.

Differentiate the parametrization and evaluate the field on the circle.

$$
\begin{aligned}
\mathbf{r}'(t)&=-\sin t\,\mathbf{i}+\cos t\,\mathbf{j}, \\
\mathbf{F}(\mathbf{r}(t))&=\sqrt{3}\cos t\,\mathbf{i}+\sqrt{3}\sin t\,\mathbf{j}+\cos t\sin t\,\mathbf{k}.
\end{aligned}
$$

$$
\begin{aligned}
\iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} &= \int_C \mathbf{F} \cdot d\mathbf{r} \\
  &= \int_0^{2\pi} (-\sqrt{3}\cos t\sin t + \sqrt{3}\sin t\cos t) \, dt = 0
\end{aligned}
$$

### 12.3 Think Further — Can we replace a spherical cap with a disk?

In Example 2, the disk at $z=\sqrt{3}$ has the same oriented boundary. The field $\mathbf{F}$ is smooth and $(\nabla\times\mathbf{F})_z=\partial_x(yz)-\partial_y(xz)=0$, so the answer is immediately zero. The disk at $z=0$ has the wrong boundary height. For a general field $\mathbf{F}$, flux through two surfaces with the same boundary can differ.

---

## 13. §13.9 The Divergence Theorem

### 13.1 Key Concepts

**Divergence Theorem (Gauss’s Theorem)**

Let $E$ be a bounded solid with piecewise smooth boundary $S=\partial E$ oriented outward. If $\mathbf{F}$ has continuous first partial derivatives on an open set containing the solid and its boundary, then

$$
\iint_S \mathbf{F} \cdot d\mathbf{S} = \iiint_E \operatorname{div} \mathbf{F} \, dV
$$

The total outward flux through a closed surface equals the integral of the divergence over the enclosed volume.

**Sources and Sinks**

- If $\operatorname{div}\mathbf{F}(P)>0$, a small region around $P$ has net outward flow. The point acts as a **source**.

- If $\operatorname{div}\mathbf{F}(P)<0$, a small region around $P$ has net inward flow. The point acts as a **sink**.

**Fundamental Theorems of Calculus**

Each theorem relates an integral of a derivative over a region to values or an integral on the boundary. Here $A=\mathbf{r}(a)$ and $B=\mathbf{r}(b)$ are the initial and terminal points of a path.

| Theorem | Formula |
|----------------------------|-------------------------------------------------|
| Fundamental theorem of calculus | $\int_a^b F'(x)\,dx=F(b)-F(a)$ |
| Fundamental theorem for line integrals | $\int_C\nabla f\cdot d\mathbf{r}=f(B)-f(A)$ |
| Green’s theorem | $\iint_D(Q_x-P_y)\,dA=\oint_C(P\,dx+Q\,dy)$ |
| Stokes’ theorem | $\iint_S(\nabla\times\mathbf{F})\cdot d\mathbf{S}=\oint_C\mathbf{F}\cdot d\mathbf{r}$ |
| Divergence theorem | $\iiint_E\nabla\cdot\mathbf{F}\,dV=\iint_S\mathbf{F}\cdot d\mathbf{S}$ |

### 13.2 Worked Examples

#### Example 1 · Flux through the Unit Sphere

Find the outward flux of $\mathbf{F}(x,y,z)=z\mathbf{i}+y\mathbf{j}+x\mathbf{k}$ through the unit sphere $S\colon x^2+y^2+z^2=1$.

**Solution**

The divergence is $\operatorname{div} \mathbf{F} = \frac{\partial}{\partial x}(z) + \frac{\partial}{\partial y}(y) + \frac{\partial}{\partial z}(x) = 1$.

Apply the divergence theorem to the unit ball $B$.

$$
\begin{aligned}
\iint_S \mathbf{F} \cdot d\mathbf{S} &= \iiint_B 1 \, dV = V(B) = \frac{4\pi}{3}
\end{aligned}
$$

#### Example 2 · Flux through a Piecewise Smooth Boundary

Let $\mathbf{F}(x, y, z) = xy\mathbf{i} + (y^2 + e^{xz^2})\mathbf{j} + \sin(xy)\mathbf{k}$. The surface $S$ bounds the solid $E$ enclosed by the parabolic cylinder $z = 1 - x^2$ and the three planes $z = 0, \; y = 0, \; y + z = 2$. Find the outward flux $\iint_S \mathbf{F} \cdot d\mathbf{S}$.

**Solution**

We have $\operatorname{div} \mathbf{F} = y + 2y + 0 = 3y$.

Use a Type 3 description of $E$. Integrating first with respect to $y$ gives the following bounds.

$$
-1\le x\le1,\qquad 0\le z\le1-x^2,\qquad 0\le y\le2-z.
$$

$$
\begin{aligned}
\iint_S \mathbf{F} \cdot d\mathbf{S} &= \iiint_E 3y \, dV \\
  &= 3 \int_{-1}^1 \int_0^{1-x^2} \int_0^{2-z} y \, dy \, dz \, dx \\
  &= 3 \int_{-1}^1 \int_0^{1-x^2} \frac{(2 - z)^2}{2} \, dz \, dx \\
  &= \frac{3}{2} \int_{-1}^1 \left[ -\frac{(2 - z)^3}{3} \right]_0^{1-x^2} dx
\end{aligned}
$$

The remaining integrand is even, so we can integrate over half the interval.

$$
\begin{aligned}
\iint_S\mathbf{F}\cdot d\mathbf{S} &= -\frac{1}{2}\int_{-1}^1\left[(x^2+1)^3-8\right]\,dx \\
  &= -\int_0^1(x^6+3x^4+3x^2-7)\,dx \\
  &= -\left[\frac{x^7}{7}+\frac{3x^5}{5}+x^3-7x\right]_0^1 = \frac{184}{35}
\end{aligned}
$$

### 13.3 Think Further — Which sign should we use for a cap?

Close the upper unit hemisphere $S$ with its base disk $D$. For $\mathbf{F}=(0,0,z+1)$, the divergence is 1, so the total flux is the half-ball’s volume $2\pi/3$. The outward normal on the base is $-\mathbf{k}$, giving flux $-\pi$. Subtracting the base flux gives $2\pi/3-(-\pi)=5\pi/3$ for the curved hemisphere.

> **Caution.** The field $\mathbf{F}=\mathbf{r}/\|\mathbf{r}\|^3$ has zero divergence away from the origin. On the unit sphere it equals the outward unit normal, so the flux is $4\pi$. The field is undefined at the origin, which prevents applying the theorem to the whole ball. If we remove a small ball about the origin, the outward normal on the inner boundary points toward the origin.

---

## 14. Practice Problems and Solutions

Choose a coordinate system or theorem before computing. When an orientation is specified, predict how reversing it will affect the result.

1. Describe the disk $x^2+y^2\le 4y$ in polar coordinates and find its area.

2. Find the volume of the solid satisfying $x^2+y^2+z^2\le4$ and $z\ge\sqrt{x^2+y^2}$.

3. Find the work done by $\mathbf{F}=(2xy,x^2+2y)$ along any smooth path from $(0,0)$ to $(2,1)$.

4. For $\mathbf{F}=(-y,x)$, find the circulation for one clockwise trip around the circle of radius 2 centered at the origin. Also find the outward flux across the circle.

5. Find the upward flux of $\mathbf{F}=(x,y,z)$ through the part of $z=4-x^2-y^2$ with $z\ge0$.

### Solutions

#### 1. Area of a Disk

The inequality $r^2\le4r\sin\theta$ gives $0\le\theta\le\pi$ and $0\le r\le4\sin\theta$. Thus

$$
\begin{aligned}
A &= \frac{1}{2}\int_0^\pi(4\sin\theta)^2\,d\theta \\
  &= 8\int_0^\pi\sin^2\theta\,d\theta = 4\pi
\end{aligned}
$$

As a check, the disk has center $(0,2)$ and radius 2.

#### 2. Volume above a Cone

The sphere is centered at the origin, so $0\le\rho\le2$. Above the cone, $0\le\phi\le\pi/4$.

$$
\begin{aligned}
V &= 2\pi\int_0^{\pi/4}\sin\phi\,d\phi\int_0^2\rho^2\,d\rho \\
  &= 2\pi\left(1-\frac{1}{\sqrt{2}}\right)\frac{8}{3} \\
  &= \frac{16\pi}{3}\left(1-\frac{1}{\sqrt{2}}\right)
\end{aligned}
$$

#### 3. Work in a Conservative Field

From $f_x=2xy$ we obtain $f=x^2y+g(y)$. Comparing the second component gives $g'(y)=2y$, so choose $f=x^2y+y^2$.

$$
W=f(2,1)-f(0,0)=4+1=5.
$$

#### 4. Circulation and Outward Flux

Green’s theorem gives counterclockwise circulation $(Q_x-P_y)\cdot4\pi=8\pi$. Reversing direction gives clockwise circulation $-8\pi$. The field is tangent everywhere on the circle, so its outward normal component and hence the outward flux are both $0$.

#### 5. Upward Flux through a Paraboloid

Close the surface with the base at $z=0$. Its flux is zero because $-z=0$ there. The divergence is 3, and the volume is

$$
V=2\pi\int_0^2(4-r^2)r\,dr=8\pi.
$$

The divergence theorem gives upward flux $3V=24\pi$. To check directly, use $\mathbf{F}\cdot\langle 2x,2y,1\rangle=4+r^2$ on the paraboloid.

$$
\iint_S\mathbf{F}\cdot d\mathbf{S}=2\pi\int_0^2(4+r^2)r\,dr=24\pi.
$$

\newpage

# Part II · 미적분학 2 — 핵심 개념과 예제

**범위 12.3, 12.5–12.7, 13.1–13.9**

## 목차

1. §12.3 극좌표에서의 이중적분
2. §12.5 삼중적분
3. §12.6 원기둥좌표에서의 삼중적분
4. §12.7 구면좌표에서의 삼중적분
5. §13.1 벡터장
6. §13.2 선적분
7. §13.3 선적분의 기본정리
8. §13.4 그린 정리
9. §13.5 회전과 발산
10. §13.6 매개곡면과 넓이
11. §13.7 면적분
12. §13.8 스토크스 정리
13. §13.9 발산 정리
14. 자가 점검 문제와 풀이

## 풀이 방법 고르기

다중적분에서는 좌표계를 정하기 전에 영역부터 그린다. 선적분과 면적분에서는 미분 요소를 먼저 본다. 길이나 넓이를 구할지, 접선 방향 성분이나 법선 방향 성분을 구할지 구별할 수 있다. 각 절의 ‘더 생각해 보기’로 개념을 확인하고 마지막 자가 점검 5문제를 풀어 본 뒤 풀이와 비교해 보자.

| 구할 양 | 먼저 확인할 것 | 풀이 방법 |
|--------------------|------------------------|-----------------------------------|
| 넓이, 부피, 질량 | 원판, 대칭축, 원점까지의 거리 | 극좌표, 원기둥좌표, 구면좌표 |
| 철사의 질량 또는 곡면의 넓이 | $ds$ 또는 $dS$ | 속력 또는 외적의 크기 |
| 일 또는 순환 | $\mathbf{F}\cdot d\mathbf{r}$ | 퍼텐셜 차이, 그린 정리, 스토크스 정리 |
| 회전의 유량 | $(\nabla\times\mathbf{F})\cdot d\mathbf{S}$ | 경계곡선에 스토크스 정리 적용 |
| 벡터장의 유량 | $\mathbf{F}\cdot d\mathbf{S}$ | 직접 적분하거나 닫힌 곡면에 발산 정리 적용 |

**표기**　따로 명시하지 않으면 $r$은 $z$축까지의 거리, $\rho$는 원점까지의 거리, $\delta$는 질량 밀도이다. 방위각(azimuthal angle) $\theta$는 양의 $x$축에서 시작하여 $xy$평면에서 잰다. 극각(polar angle) $\phi$는 양의 $z$축에서부터 잰다. $C^1$ 함수는 1계 편도함수가 모두 연속인 함수이다.

## 1. §12.3 극좌표에서의 이중적분 (Double Integrals in Polar Coordinates)

### 1.1 핵심 개념

**극좌표와 직교좌표 (Polar and Cartesian Coordinates)**

반지름이 $r\ge0$일 때 다음 변환 공식이 성립한다.

$$
\begin{aligned}
x&=r\cos\theta,\qquad y=r\sin\theta, \\
r^2&=x^2+y^2,\qquad \tan\theta=\frac{y}{x}\quad(x\ne0).
\end{aligned}
$$

**극직사각형 (Polar Rectangle)**

극직사각형은 반지름과 각도의 상한과 하한이 모두 상수인 영역이다. 이때 $0\le a\le b$이고 $0\le\beta-\alpha\le2\pi$이다.

$$
R=\{(r,\theta)\mid a\le r\le b,\ \alpha\le\theta\le\beta\}.
$$

넓이 요소(area element)는 $dA=r\,dr\,d\theta$이므로 다음 공식이 성립한다.

$$
\iint_R f(x, y) \, dA = \int_\alpha^\beta \int_a^b f(r\cos\theta, r\sin\theta) \, r \, dr \, d\theta
$$

**일반 극영역 (General Polar Regions)**

주어진 각도 범위에서 원점에서 출발하는 각 반직선이 영역 $D$와 하나의 구간에서 만나면 반지름의 범위를 $\theta$에 따라 나타낼 수 있다.

$$
D=\{(r,\theta)\mid \alpha\le\theta\le\beta,\ h_1(\theta)\le r\le h_2(\theta)\}.
$$

$$
\iint_D f(x, y) \, dA = \int_\alpha^\beta \int_{h_1(\theta)}^{h_2(\theta)} f(r\cos\theta, r\sin\theta) \, r \, dr \, d\theta
$$

넓이를 구하려면 $f(x,y)=1$로 둔다. 특히 $h_1(\theta)=0$, $h_2(\theta)=h(\theta)$이면 다음과 같다.

$$
\begin{aligned}
A(D) &= \iint_D 1 \, dA \\
  &= \int_\alpha^\beta \int_0^{h(\theta)} r \, dr \, d\theta \\
  &= \int_\alpha^\beta \frac{1}{2}[h(\theta)]^2 \, d\theta
\end{aligned}
$$

### 1.2 대표 예제

#### 예제 1 · 두 반원 사이 영역에서의 적분

윗반평면($y \ge 0$)에서 두 원 $x^2 + y^2 = 1$과 $x^2 + y^2 = 4$로 둘러싸인 영역 $R$에 대하여 $\iint_R (3x + 4y^2) \, dA$를 구하시오.

**풀이**

극좌표로 나타낸 영역은 $R=\{(r,\theta)\mid 1\le r\le2,\ 0\le\theta\le\pi\}$이다. 반지름은 1에서 2까지 변하고 각도는 반 바퀴를 돈다.

$$
\begin{aligned}
I &= \iint_R (3x + 4y^2) \, dA \\
  &= \int_0^\pi \int_1^2 (3r\cos\theta + 4r^2\sin^2\theta) \, r \, dr \, d\theta \\
  &= \int_0^\pi \left[ r^3\cos\theta + r^4\sin^2\theta \right]_{r=1}^{r=2} d\theta \\
  &= \int_0^\pi (7\cos\theta + 15\sin^2\theta) \, d\theta
\end{aligned}
$$

마지막 항에 반각공식(half-angle identity) $\sin^2\theta=\frac{1}{2}(1-\cos 2\theta)$를 적용한다.

$$
\begin{aligned}
I &= \int_0^\pi \left[7\cos\theta+\frac{15}{2}(1-\cos 2\theta)\right]d\theta \\
  &= \left[7\sin\theta+\frac{15}{2}\theta-\frac{15}{4}\sin 2\theta\right]_0^\pi \\
  &= \frac{15\pi}{2}
\end{aligned}
$$

#### 예제 2 · 중심이 원점에서 벗어난 원판 위의 부피

포물면 $z = x^2 + y^2$ 아래, $xy$평면 위, 그리고 원기둥 $x^2 + y^2 = 2x$ 내부에 있는 입체의 부피를 구하시오.

**풀이**

원기둥의 방정식을 정리하면 $(x - 1)^2 + y^2 = 1$이고, 극좌표로 바꾸면 $r^2 = 2r\cos\theta$이다. 원점 $r=0$을 제외한 경계는 $r = 2\cos\theta$이다.

밑면 원판 $D$는 오른쪽 반평면에 있으므로 극좌표 범위는 다음과 같다.

$$
-\frac{\pi}{2}\le\theta\le\frac{\pi}{2},\qquad 0\le r\le2\cos\theta.
$$

$$
\begin{aligned}
V &= \iint_D (x^2 + y^2) \, dA \\
  &= \int_{-\pi/2}^{\pi/2} \int_0^{2\cos\theta} r^2 \cdot r \, dr \, d\theta \\
  &= \int_{-\pi/2}^{\pi/2} \left[ \frac{r^4}{4} \right]_0^{2\cos\theta} d\theta \\
  &= 4 \int_{-\pi/2}^{\pi/2} \cos^4\theta \, d\theta \\
  &= 8 \int_0^{\pi/2} \left( \frac{1 + \cos 2\theta}{2} \right)^2 d\theta
\end{aligned}
$$

마지막 단계에서는 짝함수의 대칭성을 이용했다. 반각공식을 한 번 더 적용한다.

$$
\begin{aligned}
V &= 2 \int_0^{\pi/2} \left[ 1 + 2\cos 2\theta + \frac{1}{2}(1 + \cos 4\theta) \right] d\theta \\
  &= 2 \left[ \frac{3}{2}\theta + \sin 2\theta + \frac{1}{8}\sin 4\theta \right]_0^{\pi/2} \\
  &= \frac{3\pi}{2}
\end{aligned}
$$

### 1.3 더 생각해 보기 — 왜 넓이 요소에 $r$이 붙을까?

각도 $d\theta$에 해당하는 호의 길이는 $r\,d\theta$다. 여기에 두께 $dr$을 곱하면 얇은 부채꼴 띠의 넓이를 근사할 수 있다. 반지름 $a$인 원판에서 $\int_0^{2\pi}\int_0^a r\,dr\,d\theta=\pi a^2$로 검산할 수 있다.

> **주의**　$\tan\theta=y/x$는 $x\ne0$일 때만 쓸 수 있고 사분면을 구별하지 못한다. $(-1,1)$의 각은 $3\pi/4$이다. 예제 2에서는 $0\le r\le2\cos\theta$이므로 $\cos\theta\ge0$인 오른쪽 반평면만 훑는다.

---

## 2. §12.5 삼중적분 (Triple Integrals)

### 2.1 핵심 개념

**푸비니 정리 (Fubini’s Theorem)**

$f$가 직육면체 $B = [a, b] \times [c, d] \times [r, s]$에서 연속이면, 6가지 적분 순서 중 어느 것을 택해도 값이 같다.

$$
\iiint_B f(x, y, z) \, dV = \int_r^s \int_c^d \int_a^b f(x, y, z) \, dx \, dy \, dz
$$

**입체영역의 사영 (Projections of a Solid)**

입체영역 $E$를 좌표평면에 사영하여 영역 $D$를 얻는다. 그 평면에 수직인 방향으로 먼저 적분한다.

**제1형(Type 1) · $xy$평면으로 사영**

$$
E=\{(x,y,z)\mid (x,y)\in D,\ u_1(x,y)\le z\le u_2(x,y)\}.
$$

$$
\iiint_E f(x, y, z) \, dV = \iint_D \left[ \int_{u_1(x, y)}^{u_2(x, y)} f(x, y, z) \, dz \right] dA
$$

**제2형(Type 2) · $yz$평면으로 사영**

$$
E=\{(x,y,z)\mid (y,z)\in D,\ u_1(y,z)\le x\le u_2(y,z)\}.
$$

$$
\iiint_E f(x, y, z) \, dV = \iint_D \left[ \int_{u_1(y, z)}^{u_2(y, z)} f(x, y, z) \, dx \right] dA
$$

**제3형(Type 3) · $xz$평면으로 사영**

$$
E=\{(x,y,z)\mid (x,z)\in D,\ u_1(x,z)\le y\le u_2(x,z)\}.
$$

$$
\iiint_E f(x, y, z) \, dV = \iint_D \left[ \int_{u_1(x, z)}^{u_2(x, z)} f(x, y, z) \, dy \right] dA
$$

> **주의**　반복적분(iterated integral)에서 가장 안쪽 적분 한계는 최대 두 변수에, 중간 적분 한계는 최대 한 변수에 의존할 수 있다. 가장 바깥쪽 적분 한계는 상수여야 한다.

$1$을 적분하면 입체의 부피 $V(E)=\iiint_E 1\,dV$를 얻는다.

### 2.2 대표 예제

#### 예제 1 · 제1형 영역인 사면체

네 평면 $x = 0, \; y = 0, \; z = 0, \; x + y + z = 1$로 둘러싸인 사면체 $E$에 대해 $\iiint_E z \, dV$를 계산하시오.

**풀이**

아래 경계는 $z = 0$, 위 경계는 $z = 1 - x - y$이며, $xy$평면으로의 사영 $D$는 $0 \le x \le 1, \; 0 \le y \le 1 - x$인 삼각형이다.

$$
\begin{aligned}
\iiint_E z \, dV &= \int_0^1 \int_0^{1-x} \int_0^{1-x-y} z \, dz \, dy \, dx \\
  &= \frac{1}{2} \int_0^1 \int_0^{1-x} (1 - x - y)^2 \, dy \, dx \\
  &= \frac{1}{2} \int_0^1 \left[ -\frac{(1 - x - y)^3}{3} \right]_{y=0}^{y=1-x} dx \\
  &= \frac{1}{6} \int_0^1 (1 - x)^3 \, dx \\
  &= \frac{1}{6} \left[ -\frac{(1 - x)^4}{4} \right]_0^1 = \frac{1}{24}
\end{aligned}
$$

#### 예제 2 · 제3형 영역과 $xz$평면의 극좌표

포물면 $y = x^2 + z^2$과 평면 $y = 4$로 둘러싸인 영역 $E$에 대해 $\iiint_E \sqrt{x^2 + z^2} \, dV$를 계산하시오.

**풀이**

제3형 영역으로 보면 $y$의 하한은 $x^2+z^2$, 상한은 $4$이다. $xz$평면으로의 사영은 원판 $D_3=\{(x,z)\mid x^2+z^2\le4\}$이다.

$$
\begin{aligned}
I &= \iiint_E \sqrt{x^2 + z^2} \, dV \\
  &= \iint_{D_3} \left[ \int_{x^2+z^2}^4 \sqrt{x^2 + z^2} \, dy \right] dA \\
  &= \iint_{D_3} (4 - x^2 - z^2)\sqrt{x^2 + z^2} \, dA
\end{aligned}
$$

$xz$평면에서 극좌표 $x=r\cos\theta,\ z=r\sin\theta$를 쓰면 $0\le r\le2,\ 0\le\theta\le2\pi$이다. 여기서 반지름은 $y$축까지의 거리이다.

$$
\begin{aligned}
I &= \int_0^{2\pi} \int_0^2 (4-r^2)\cdot r\cdot r\,dr\,d\theta \\
  &= 2\pi\left[\frac{4r^3}{3}-\frac{r^5}{5}\right]_0^2 = \frac{128\pi}{15}
\end{aligned}
$$

### 2.3 더 생각해 보기 — 적분 순서를 바꾸면 무엇을 다시 구할까?

예제 1에서 $z$를 고정하면 단면은 $x,y\ge0,\ x+y\le1-z$인 삼각형이고 넓이는 $(1-z)^2/2$이다. 따라서 다음을 얻는다.

$$
\begin{aligned}
\int_0^1\int_0^{1-z}\int_0^{1-z-x} z\,dy\,dx\,dz &= \frac{1}{2}\int_0^1 z(1-z)^2\,dz \\
  &= \frac{1}{24}
\end{aligned}
$$

같은 방법으로 $z$ 대신 1을 적분하면 부피는 $1/6$이다. 따라서 평균 높이는 $(1/24)/(1/6)=1/4$이다. 이는 밀도가 일정한 사면체의 무게중심 높이와 일치한다.

---

## 3. §12.6 원기둥좌표에서의 삼중적분 (Triple Integrals in Cylindrical Coordinates)

### 3.1 핵심 개념

**원기둥좌표 (Cylindrical Coordinates)**

원기둥좌표 $(r,\theta,z)$는 극좌표 $(r,\theta)$를 $xy$평면에 사용하고 높이 $z$를 더한 것이다. 두 좌표계에서 높이는 같다.

$$
\begin{aligned}
x&=r\cos\theta,\qquad y=r\sin\theta, \\
r^2&=x^2+y^2,\qquad \tan\theta=\frac{y}{x}\quad(x\ne0).
\end{aligned}
$$

**주요 곡면 (Common Surfaces)**

- $r=c$이고 $c>0$이면 $z$축을 중심축으로 하는 원기둥이다.

- $\theta=c$는 $z$축을 경계로 하는 수직 반평면(half-plane)이다. $r\ge0$이므로 반대편 반평면의 각은 $c+\pi$이다.

- $z=c$는 수평면이다.

- $z=r$은 위쪽 원뿔 $z^2=x^2+y^2,\ z\ge0$을 나타낸다. 부호 조건을 빼고 제곱한 식만 쓰면 아래쪽 원뿔도 포함된다.

**삼중적분 공식 (Triple Integration)**

피적분함수나 경계에 $x^2+y^2$이 나타나거나 입체가 $z$축에 대해 대칭이면 원기둥좌표가 유용하다. 부피 요소(volume element)는 $dV=r\,dz\,dr\,d\theta$이다.

아래쪽과 위쪽 경계면을 $U_i(r,\theta)=u_i(r\cos\theta,r\sin\theta)$로 쓰자. 여기서 $i=1,2$이다. 입체 $E$의 범위를 다음과 같이 둔다.

$$
\begin{aligned}
\alpha&\le\theta\le\beta,\qquad h_1(\theta)\le r\le h_2(\theta), \\
U_1(r,\theta)&\le z\le U_2(r,\theta).
\end{aligned}
$$

이때 삼중적분은 다음과 같다.

$$
\begin{aligned}
\iiint_E f\,dV &=\int_\alpha^\beta\int_{h_1(\theta)}^{h_2(\theta)}\int_{U_1(r,\theta)}^{U_2(r,\theta)} \\
  &\qquad f(r\cos\theta,r\sin\theta,z)\,r\,dz\,dr\,d\theta.
\end{aligned}
$$

### 3.2 대표 예제

#### 예제 1 · 직교좌표에서 원기둥좌표로 변환

다음 반복적분을 원기둥좌표를 이용하여 계산하시오.

$$
\int_{-2}^2 \int_{-\sqrt{4-x^2}}^{\sqrt{4-x^2}} \int_{\sqrt{x^2+y^2}}^2 (x^2 + y^2) \, dz \, dy \, dx
$$

**풀이**

적분 영역 $E$는 $xy$평면의 사영이 원판 $x^2 + y^2 \le 4$이고, 아래 경계는 원뿔 $z = \sqrt{x^2 + y^2} = r$, 위 경계는 평면 $z = 2$이다.

따라서 적분 범위는 다음과 같다.

$$
0\le\theta\le2\pi,\qquad 0\le r\le2,\qquad r\le z\le2.
$$

$$
\begin{aligned}
\iiint_E (x^2 + y^2) \, dV &= \int_0^{2\pi} \int_0^2 \int_r^2 r^2 \cdot r \, dz \, dr \, d\theta \\
  &= \int_0^{2\pi} d\theta \int_0^2 r^3(2 - r) \, dr \\
  &= 2\pi \left[ \frac{1}{2}r^4 - \frac{1}{5}r^5 \right]_0^2 \\
  &= 2\pi \left( 8 - \frac{32}{5} \right) = \frac{16\pi}{5}
\end{aligned}
$$

#### 예제 2 · 밀도가 변하는 입체의 질량

원기둥 $x^2 + y^2 = 1$ 내부, 평면 $z = 4$ 아래, 포물면 $z = 1 - x^2 - y^2$ 위에 있는 입체 $E$의 밀도가 $z$축으로부터의 거리에 비례($\delta = K\sqrt{x^2+y^2} = Kr$)할 때, 입체 $E$의 질량 $m$을 구하시오.

**풀이**

원기둥좌표에서 영역은 다음과 같다.

$$
0\le\theta\le2\pi,\qquad 0\le r\le1,\qquad 1-r^2\le z\le4.
$$

$$
\begin{aligned}
m &= \iiint_E K\sqrt{x^2 + y^2} \, dV \\
  &= \int_0^{2\pi} \int_0^1 \int_{1-r^2}^4 (Kr) \cdot r \, dz \, dr \, d\theta \\
  &= K \int_0^{2\pi} d\theta \int_0^1 r^2 [4 - (1 - r^2)] \, dr \\
  &= 2\pi K \int_0^1 (3r^2 + r^4) \, dr \\
  &= 2\pi K \left[ r^3 + \frac{r^5}{5} \right]_0^1 = \frac{12\pi K}{5}
\end{aligned}
$$

### 3.3 더 생각해 보기 — $r$이 두 번 나오면 중복일까?

예제 2에서 하나는 밀도 $\delta=Kr$에서, 다른 하나는 $dV$에서 나온다. 밀도를 1로 바꿔 부피를 구하면 $2\pi\int_0^1(3+r^2)r\,dr=7\pi/2$이다. $K>0$일 때 밀도가 $K$를 넘지 않으므로 답도 $K$와 부피의 곱을 넘지 않아야 한다.

---

## 4. §12.7 구면좌표에서의 삼중적분 (Triple Integrals in Spherical Coordinates)

### 4.1 핵심 개념

**구면좌표 (Spherical Coordinates)**

점 $P$의 구면좌표가 $(\rho,\theta,\phi)$이면 원점까지의 거리는 $\rho=|OP|\ge0$이다. 방위각 $\theta$는 원기둥좌표의 각과 같다. 극각 $\phi$는 양의 $z$축과 반직선 $OP$ 사이의 각이다.

$$
0\le\theta\le2\pi,\qquad 0\le\phi\le\pi.
$$

$$
\begin{aligned}
x&=\rho\sin\phi\cos\theta,\qquad y=\rho\sin\phi\sin\theta, \\
z&=\rho\cos\phi,\qquad \rho^2=x^2+y^2+z^2.
\end{aligned}
$$

**주요 곡면 (Common Surfaces)**

- $\rho=c$이고 $c>0$이면 원점이 중심이고 반지름이 $c$인 구면이다.

- $\theta=c$는 수직 반평면이다.

- $\phi=c$는 $0<c<\pi$이고 $c\ne\pi/2$일 때 원뿔의 한쪽 면이다. $c=\pi/2$이면 $xy$평면이다. $c=0$과 $c=\pi$이면 각각 양과 음의 $z$축 방향 반직선이다.

**구면 쐐기에서의 적분 (Integration over a Spherical Wedge)**

부피 요소는 $dV=\rho^2\sin\phi\,d\rho\,d\theta\,d\phi$이다. 구면 쐐기(spherical wedge) $E$의 적분 한계는 모두 상수이다.

$$
a\le\rho\le b,\qquad \alpha\le\theta\le\beta,\qquad c\le\phi\le d.
$$

구면좌표로 바꾼 피적분함수를 $\widetilde f$로 쓰면 다음과 같다.

$$
\begin{aligned}
\widetilde f(\rho,\theta,\phi)&=f(\rho\sin\phi\cos\theta,\rho\sin\phi\sin\theta,\rho\cos\phi), \\
\iiint_E f\,dV&=\int_c^d\int_\alpha^\beta\int_a^b \widetilde f(\rho,\theta,\phi)\,\rho^2\sin\phi\,d\rho\,d\theta\,d\phi.
\end{aligned}
$$

### 4.2 대표 예제

#### 예제 1 · 단위구에서의 적분

단위구 $B = \{(x, y, z) \mid x^2 + y^2 + z^2 \le 1\}$에 대하여 $\iiint_B e^{(x^2 + y^2 + z^2)^{3/2}} \, dV$를 계산하시오.

**풀이**

$x^2+y^2+z^2=\rho^2$이므로 지수는 $\rho^3$이 된다. 적분 범위는 다음과 같다.

$$
0\le\rho\le1,\qquad 0\le\theta\le2\pi,\qquad 0\le\phi\le\pi.
$$

세 변수에 대한 적분을 각각 분리한다. 반지름에 대한 적분에는 $u=\rho^3$을 대입한다.

$$
\begin{aligned}
\iiint_B e^{(x^2+y^2+z^2)^{3/2}} \, dV &= \int_0^\pi \int_0^{2\pi} \int_0^1 e^{(\rho^2)^{3/2}} \rho^2\sin\phi \, d\rho \, d\theta \, d\phi \\
  &= \left( \int_0^\pi \sin\phi \, d\phi \right) \left( \int_0^{2\pi} d\theta \right) \left( \int_0^1 \rho^2 e^{\rho^3} \, d\rho \right) \\
  &= [-\cos\phi]_0^\pi (2\pi) \left[ \frac{1}{3}e^{\rho^3} \right]_0^1 \\
  &= \frac{4\pi}{3}(e - 1)
\end{aligned}
$$

#### 예제 2 · 원뿔과 구면으로 둘러싸인 입체의 부피

원뿔 $z = \sqrt{x^2 + y^2}$ 위와 구 $x^2 + y^2 + z^2 = z$ 내부에 있는 입체 $E$의 부피를 구면좌표로 구하시오.

**풀이**

구면의 방정식은 $\rho^2=\rho\cos\phi$이므로 $\rho=0$이거나 $\rho=\cos\phi$이다. 두 번째 해가 각 반직선의 바깥 경계를 나타낸다.

원점을 제외하면 원뿔 $z=\sqrt{x^2+y^2}$에서 $\rho\cos\phi=\rho\sin\phi$이므로 $\phi=\pi/4$이다. 원뿔 위쪽 입체의 범위는 다음과 같다.

$$
0\le\theta\le2\pi,\qquad 0\le\phi\le\frac{\pi}{4},\qquad 0\le\rho\le\cos\phi.
$$

$$
\begin{aligned}
V(E) &= \int_0^{2\pi} \int_0^{\pi/4} \int_0^{\cos\phi} \rho^2\sin\phi \, d\rho \, d\phi \, d\theta \\
  &= \int_0^{2\pi} d\theta \int_0^{\pi/4} \sin\phi \left[ \frac{\rho^3}{3} \right]_0^{\cos\phi} d\phi \\
  &= \frac{2\pi}{3} \int_0^{\pi/4} \sin\phi \cos^3\phi \, d\phi \\
  &= \frac{2\pi}{3} \left[ -\frac{\cos^4\phi}{4} \right]_0^{\pi/4} \\
  &= \frac{2\pi}{3} \left( -\frac{1}{16} + \frac{1}{4} \right) = \frac{\pi}{8}
\end{aligned}
$$

### 4.3 더 생각해 보기 — 원뿔 위쪽에서 왜 $\phi$가 작아질까?

$r=\rho\sin\phi$, $z=\rho\cos\phi$이므로 $z\ge r$이면 원점 밖에서 $\cos\phi\ge\sin\phi$이다. 양의 $z$축 위의 점이 포함되는지 확인하면 $0\le\phi\le\pi/4$를 고르기 쉽다.

예제 2의 구는 $x^2+y^2+(z-1/2)^2=1/4$이다. 중심이 원점에서 벗어나므로 바깥 경계 $\rho=\cos\phi$가 각에 따라 달라진다. 부피 요소의 세 길이는 $d\rho$, $\rho\,d\phi$, $\rho\sin\phi\,d\theta$이다. 마지막 길이는 위도원의 반지름이 $r$이기 때문에 생긴다.

---

## 5. §13.1 벡터장 (Vector Fields)

### 5.1 핵심 개념

**벡터장 (Vector Field)**

벡터장은 정의역의 각 점에 하나의 벡터를 대응시키는 함수이다. 평면에서는 각 점 $(x,y)\in D\subseteq\mathbb{R}^2$에 2차원 벡터를 대응시킨다.

$$
\mathbf{F}(x,y)=P(x,y)\mathbf{i}+Q(x,y)\mathbf{j}.
$$

공간에서는 각 점 $(x,y,z)\in E\subseteq\mathbb{R}^3$에 3차원 벡터를 대응시킨다.

$$
\mathbf{F}(x,y,z)=P\mathbf{i}+Q\mathbf{j}+R\mathbf{k}.
$$

벡터장이 연속일 필요충분조건은 각 성분함수가 모두 연속인 것이다.

**기울기 벡터장 (Gradient Vector Field)**

미분 가능한 스칼라 함수(scalar function) $f$의 기울기(gradient)는 벡터장을 이룬다. 3차원에서는 다음과 같다.

$$
\nabla f(x, y, z) = f_x \mathbf{i} + f_y \mathbf{j} + f_z \mathbf{k}
$$

**보존적 벡터장 (Conservative Vector Field)**

벡터장 $\mathbf{F}$에 대해 $\mathbf{F}=\nabla f$를 만족하는 스칼라 함수 $f$가 있으면 이 장을 보존적 벡터장이라 한다. 이때 스칼라 함수를 퍼텐셜 함수(potential function)라고 한다.

예를 들어 다음 중력장은 $\mathbf{x}\ne\mathbf{0}$에서 보존적이다. 오른쪽 함수가 이 장의 퍼텐셜 함수이다.

$$
\mathbf{F}(\mathbf{x})=-\frac{mMG}{\|\mathbf{x}\|^3}\mathbf{x},\qquad f(x,y,z)=\frac{mMG}{\sqrt{x^2+y^2+z^2}}.
$$

### 5.2 대표 예제

#### 예제 1 · 기울기 벡터장 구하기

스칼라 함수 $f(x, y) = x^2y - y^3$의 기울기 벡터장 $\nabla f$를 구하시오.

**풀이**

$$
\begin{aligned}
\nabla f(x, y) &= \frac{\partial f}{\partial x}\mathbf{i} + \frac{\partial f}{\partial y}\mathbf{j} \\
  &= 2xy\mathbf{i} + (x^2 - 3y^2)\mathbf{j}
\end{aligned}
$$

기울기가 0이 아닌 곳에서 기울기 벡터는 등위곡선(level curve)에 수직이다. 이웃한 등위곡선 사이의 함수값 차이가 작고 일정하면 곡선이 조밀한 곳일수록 일반적으로 기울기 벡터의 크기가 크다.

### 5.3 더 생각해 보기 — 기울기는 왜 등위곡선에 수직일까?

등위곡선 위에서는 $f(\mathbf{r}(t))$가 일정하다. 연쇄법칙으로 $\nabla f\cdot\mathbf{r}'(t)=0$이다. 예제 1의 $(1,1)$에서 기울기는 $\langle 2,-2\rangle$이므로 접선 방향으로 $\langle 1,1\rangle$을 택할 수 있다. 기울기가 0이면 이 식만으로 접선 방향을 정할 수 없다.

---

## 6. §13.2 선적분 (Line Integrals)

### 6.1 핵심 개념

**호의 길이에 대한 선적분 (Line Integrals with Respect to Arc Length)**

매끄러운 곡선 $C$를 다음과 같이 매개화하자.

$$
\mathbf{r}(t)=\langle x(t),y(t),z(t)\rangle,\qquad a\le t\le b.
$$

호의 길이 요소 $ds=\|\mathbf{r}'(t)\|\,dt$에는 속력(speed)이 들어간다. 따라서 다음과 같다.

$$
\begin{aligned}
\int_C f\,ds&=\int_a^b f(\mathbf{r}(t))\,\|\mathbf{r}'(t)\|\,dt \\
  &=\int_a^b f(x(t),y(t),z(t))\sqrt{x'(t)^2+y'(t)^2+z'(t)^2}\,dt.
\end{aligned}
$$

조각별로 매끄러운(piecewise smooth) 곡선 $C=C_1\cup\cdots\cup C_n$에서는 각 조각의 선적분을 더한다.

**좌표에 대한 선적분 (Line Integrals with Respect to Coordinates)**

성분함수 $P,Q,R$에 곡선의 좌표를 대입한다. 예를 들어 $P(t)=P(\mathbf{r}(t))$로 줄여 쓰고 나머지 성분도 같은 방식으로 나타낸다.

$$
\int_C (P\,dx+Q\,dy+R\,dz)=\int_a^b [P(t)x'(t)+Q(t)y'(t)+R(t)z'(t)]\,dt.
$$

$\mathbf{r}_0$에서 $\mathbf{r}_1$로 향하는 선분(line segment)은 다음과 같이 매개화한다.

$$
\mathbf{r}(t)=(1-t)\mathbf{r}_0+t\mathbf{r}_1,\qquad 0\le t\le1.
$$

**방향 (Orientation)**

곡선을 반대로 따라가도 호의 길이는 변하지 않는다. 좌표에 대한 선적분과 일은 부호가 바뀐다.

$$
\begin{aligned}
\int_{-C} f\,ds&=\int_C f\,ds,\qquad \int_{-C} f\,dx=-\int_C f\,dx, \\
\int_{-C}\mathbf{F}\cdot d\mathbf{r}&=-\int_C\mathbf{F}\cdot d\mathbf{r}.
\end{aligned}
$$

**벡터장이 한 일 (Work Done by a Vector Field)**

$\mathbf{F}=\langle P,Q,R\rangle$이고 $\mathbf{T}$가 진행 방향의 단위접선벡터(unit tangent vector)이면 벡터장이 한 일(work)은 다음과 같다.

$$
\begin{aligned}
\int_C \mathbf{F}\cdot d\mathbf{r} &= \int_a^b\mathbf{F}(\mathbf{r}(t))\cdot\mathbf{r}'(t)\,dt \\
  &= \int_C \mathbf{F}\cdot\mathbf{T}\,ds = \int_C(P\,dx+Q\,dy+R\,dz)
\end{aligned}
$$

### 6.2 대표 예제

#### 예제 1 · 호의 길이에 대한 선적분

$C$가 단위원 $x^2 + y^2 = 1$의 윗반원($y \ge 0$)일 때, $\int_C (2 + x^2 y) \, ds$를 계산하시오.

**풀이**

$C$를 $x = \cos t, \; y = \sin t \; (0 \le t \le \pi)$로 매개화하면, $ds = \sqrt{(-\sin t)^2 + (\cos t)^2} \, dt = dt$이다.

$$
\begin{aligned}
\int_C (2 + x^2 y) \, ds &= \int_0^\pi (2 + \cos^2 t \sin t) \, dt \\
  &= \left[ 2t - \frac{\cos^3 t}{3} \right]_0^\pi = 2\pi + \frac{2}{3}
\end{aligned}
$$

#### 예제 2 · 공간곡선을 따라 벡터장이 한 일

$\mathbf{F}(x, y, z) = xy\mathbf{i} + yz\mathbf{j} + zx\mathbf{k}$이고 곡선 $C$가 $\mathbf{r}(t) = t\mathbf{i} + t^2\mathbf{j} + t^3\mathbf{k} \; (0 \le t \le 1)$일 때, $\int_C \mathbf{F} \cdot d\mathbf{r}$를 계산하시오.

**풀이**

$\mathbf{r}'(t) = \mathbf{i} + 2t\mathbf{j} + 3t^2\mathbf{k}$이고, $\mathbf{F}(\mathbf{r}(t)) = t^3\mathbf{i} + t^5\mathbf{j} + t^4\mathbf{k}$이다.

$$
\begin{aligned}
\int_C \mathbf{F} \cdot d\mathbf{r} &= \int_0^1 \mathbf{F}(\mathbf{r}(t)) \cdot \mathbf{r}'(t) \, dt \\
  &= \int_0^1 (t^3 + 2t^6 + 3t^6) \, dt \\
  &= \int_0^1 (t^3 + 5t^6) \, dt \\
  &= \left[ \frac{t^4}{4} + \frac{5t^7}{7} \right]_0^1 = \frac{27}{28}
\end{aligned}
$$

### 6.3 더 생각해 보기 — 같은 원을 거꾸로 돌면?

단위원을 반시계로 한 바퀴 돌 때 $\mathbf{r}(t)=(\cos t,\sin t)$이고 $\mathbf{F}=(-y,x)$이면 $\mathbf{F}(\mathbf{r}(t))=\mathbf{r}'(t)$이다. 따라서 길이와 일은 모두 $2\pi$다. 시계 방향으로 돌면 속력은 그대로이고 접선이 뒤집혀 길이는 $2\pi$, 일은 $-2\pi$다.

---

## 7. §13.3 선적분의 기본정리 (The Fundamental Theorem for Line Integrals)

### 7.1 핵심 개념

**선적분의 기본정리 (Fundamental Theorem for Line Integrals)**

$C$가 $\mathbf{r}(t)$로 매개화된 조각별로 매끄러운 곡선이고 $a\le t\le b$라 하자. 곡선을 따라 $\nabla f$가 연속이면 다음이 성립한다.

$$
\int_C \nabla f \cdot d\mathbf{r} = f(\mathbf{r}(b)) - f(\mathbf{r}(a))
$$

**경로 독립성 (Path Independence)**

선적분 $\int_C\mathbf{F}\cdot d\mathbf{r}$의 값이 영역 $D$ 안에서 두 끝점에 의해서만 결정되면 경로에 무관하다고 한다. 이는 영역 안의 모든 닫힌 경로에서 다음 식이 성립하는 것과 동치이다.

$$
\oint_C\mathbf{F}\cdot d\mathbf{r}=0.
$$

$D$가 열린 연결 영역이고 $\mathbf{F}$가 연속이면 경로 독립성은 퍼텐셜 함수 $f$가 존재하여 $\mathbf{F}=\nabla f$인 것과 동치이다.

**평면에서의 보존장 판정법 (Test for a Conservative Field in the Plane)**

$C^1$ 벡터장 $\mathbf{F}=P\mathbf{i}+Q\mathbf{j}$가 보존적이면 다음 조건을 만족한다.

$$
P_y=Q_x,\qquad \frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x}.
$$

열린 단순연결 영역(open, simply connected domain)에서는 역도 성립한다. 이런 영역 안의 모든 닫힌 곡선은 영역을 벗어나지 않고 한 점으로 연속적으로 줄일 수 있다.

**에너지 보존 법칙 (Conservation of Energy)**

보존력만 작용한다고 하자. 힘을 $\mathbf{F}=-\nabla U$로 쓸 때 $U$는 퍼텐셜 에너지(potential energy)이고 $K=\tfrac{1}{2}m\|\mathbf{v}\|^2$는 운동 에너지(kinetic energy)이다. 이때 다음이 성립한다.

$$
U(A)+K(A)=U(B)+K(B).
$$

### 7.2 대표 예제

#### 예제 1 · 보존장 판정과 퍼텐셜 함수를 이용한 선적분

$\mathbf{F}(x, y) = (3 + 2xy)\mathbf{i} + (x^2 - 3y^2)\mathbf{j}$에 대하여 (a) $\mathbf{F} = \nabla f$인 $f$를 구하고, (b) 곡선 $C\colon \mathbf{r}(t) = e^t\sin t \mathbf{i} + e^t\cos t \mathbf{j} \; (0 \le t \le \pi)$를 따라 $\int_C \mathbf{F} \cdot d\mathbf{r}$를 계산하시오.

**풀이**

**(a)** $P_y = 2x = Q_x$이고 정의역 $\mathbb{R}^2$는 열린 단순연결 영역이므로 $\mathbf{F}$는 보존적이다.

$f_x = 3 + 2xy$를 $x$에 대해 적분하면 $f(x, y) = 3x + x^2 y + g(y)$.

$y$로 미분한 뒤 두 번째 성분과 비교한다.

$$
\begin{aligned}
f_y&=x^2+g'(y)=x^2-3y^2, \\
g'(y)&=-3y^2,\qquad g(y)=-y^3+K, \\
f(x,y)&=3x+x^2y-y^3+K.
\end{aligned}
$$

**(b)** 시점은 $\mathbf{r}(0)=(0,1)$, 종점은 $\mathbf{r}(\pi)=(0,-e^\pi)$이다. $K=0$으로 놓고 선적분의 기본정리를 적용한다.

$$
\begin{aligned}
\int_C \mathbf{F} \cdot d\mathbf{r} &= f(0, -e^\pi) - f(0, 1) = e^{3\pi} - (-1) \\
  &= e^{3\pi} + 1
\end{aligned}
$$

#### 예제 2 · 3차원 퍼텐셜 함수 구하기

$\mathbf{F}(x, y, z) = y^2\mathbf{i} + (2xy + e^{3z})\mathbf{j} + 3ye^{3z}\mathbf{k}$에 대해 $\nabla f = \mathbf{F}$인 $f$를 구하시오.

**풀이**

첫 번째 성분을 적분하면 $f_x=y^2\implies f(x,y,z)=xy^2+g(y,z)$이다.

나머지 두 성분을 차례로 편도함수와 비교한다.

$$
\begin{aligned}
f_y&=2xy+g_y(y,z)=2xy+e^{3z}, \\
g_y(y,z)&=e^{3z},\qquad g(y,z)=ye^{3z}+h(z), \\
f_z&=3ye^{3z}+h'(z)=3ye^{3z}, \\
h'(z)&=0,\qquad h(z)=K.
\end{aligned}
$$

따라서 $f(x, y, z) = xy^2 + ye^{3z} + K$.

### 7.3 더 생각해 보기 — 왜 적분상수를 $g(y,z)$로 쓸까?

$x$로 편미분하면 $y,z$만의 함수는 모두 사라진다. 예제 2에서 처음부터 상수만 더하면 $ye^{3z}$를 놓친다. 마지막에 세 방향으로 다시 미분해 원래 성분이 모두 나오는지 확인한다.

> **주의**　수학에서는 $\mathbf{F}=\nabla f$로 두고 물리에서는 $\mathbf{F}=-\nabla U$로 두므로 $f=-U+C$이다. 따라서 힘이 한 일은 $f(B)-f(A)=U(A)-U(B)$이다.

---

## 8. §13.4 그린 정리 (Green’s Theorem)

### 8.1 핵심 개념

**양의 방향 (Positive Orientation)**

경계곡선 $C$를 따라갈 때 영역 $D$가 항상 왼쪽에 놓이는 방향이 양의 방향이다. 하나의 단순 닫힌 곡선에서는 반시계 방향이다.

**그린 정리 (Green’s Theorem)**

$C$가 양의 방향을 갖는 조각별로 매끄러운 단순 닫힌 곡선이고 $D$가 이 곡선으로 둘러싸인 영역이라 하자. $P$와 $Q$가 이 영역과 경계를 포함하는 열린 집합에서 연속인 1계 편도함수를 가지면 다음이 성립한다.

$$
\oint_C(P\,dx+Q\,dy)=\iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)dA.
$$

**넓이 공식 (Area Formulas)**

$P$와 $Q$를 $Q_x-P_y=1$이 되도록 택하면 다음 세 가지 넓이 공식을 얻는다.

$$
A(D)=\oint_C x\,dy=-\oint_C y\,dx=\frac{1}{2}\oint_C(x\,dy-y\,dx).
$$

> **주의**　구멍이 있는 영역에서는 바깥 경계 $C_1$을 반시계 방향으로, 안쪽 경계 $C_2$를 시계 방향으로 돈다. 그러면 모든 경계에서 영역이 왼쪽에 놓이므로 그린 정리를 그대로 쓸 수 있다.

### 8.2 대표 예제

#### 예제 1 · 원판의 넓이를 이용한 순환 계산

$C$가 양의 방향으로 도는 원 $x^2+y^2=9$일 때 다음 적분을 구하시오.

$$
\oint_C\left[(3y-e^{\sin x})\,dx+(7x+\sqrt{y^4+1})\,dy\right].
$$

**풀이**

$P = 3y - e^{\sin x}, \; Q = 7x + \sqrt{y^4 + 1}$이므로 $Q_x = 7, \; P_y = 3$이다.

반지름이 3인 원판 $D$에 그린 정리를 적용한다.

$$
\oint_C(P\,dx+Q\,dy)=\iint_D(7-3)\,dA=4A(D)=4\pi(3)^2=36\pi
$$

#### 예제 2 · 구멍이 있는 영역

$\mathbf{F}(x, y) = \frac{-y\mathbf{i} + x\mathbf{j}}{x^2 + y^2}$일 때, 원점을 내부에 두고 원점을 지나지 않는 조각별로 매끄러운 단순 닫힌 곡선 $C$를 양의 방향으로 돌면 $\oint_C \mathbf{F} \cdot d\mathbf{r} = 2\pi$임을 보이시오.

**풀이**

원점에서 $\mathbf{F}$가 정의되지 않으므로, $C$ 내부에 원점이 중심이고 반지름이 $a$인 작은 원 $C'$(반시계 방향)을 잡는다. $C$와 $C'$ 사이의 영역을 $D$라 하면 $\partial D = C \cup (-C')$이다.

영역 $D$에서 $Q_x=(y^2-x^2)/(x^2+y^2)^2=P_y$이므로 그린 정리에 따라 다음을 얻는다.

$$
\begin{aligned}
\int_C \mathbf{F}\cdot d\mathbf{r}+\int_{-C'}\mathbf{F}\cdot d\mathbf{r}&=\iint_D (Q_x-P_y)\,dA=0, \\
\int_C\mathbf{F}\cdot d\mathbf{r}&=\int_{C'}\mathbf{F}\cdot d\mathbf{r}.
\end{aligned}
$$

작은 원을 $\mathbf{r}(t)=a\cos t\,\mathbf{i}+a\sin t\,\mathbf{j}$로 매개화한다. 범위는 $0\le t\le2\pi$이다.

$$
\begin{aligned}
\int_{C'} \mathbf{F} \cdot d\mathbf{r} &= \int_0^{2\pi} \frac{(-a\sin t)(-a\sin t) + (a\cos t)(a\cos t)}{a^2} \, dt \\
  &= \int_0^{2\pi} 1 \, dt = 2\pi
\end{aligned}
$$

### 8.3 더 생각해 보기 — 구멍이 있으면 항상 보존장이 아닐까?

원점을 뺀 평면에서 예제 2의 장은 원점을 감싸는 원을 반시계 방향으로 한 바퀴 돌 때 순환이 $2\pi$이므로 보존장이 아니다. 같은 정의역에서 $\mathbf{G}=(x,y)/(x^2+y^2)$는 $\frac{1}{2}\ln(x^2+y^2)$의 기울기이므로 보존장이다. 구멍이 있으면 $P_y=Q_x$만으로 결론을 내릴 수 없다.

**유량 형식의 부호**　양의 방향으로 걸을 때 바깥은 오른쪽이다. 접선 변위 $(dx,dy)$를 시계 방향으로 $90^\circ$ 돌리면 $\mathbf{n}\,ds=(dy,-dx)$이므로 바깥 유량은 $\oint_C(P\,dy-Q\,dx)$이다.

---

## 9. §13.5 회전과 발산 (Curl and Divergence)

### 9.1 핵심 개념

**벡터 미분 연산자 (The Del Operator)**

$$
\nabla=\mathbf{i}\frac{\partial}{\partial x}+\mathbf{j}\frac{\partial}{\partial y}+\mathbf{k}\frac{\partial}{\partial z}.
$$

**회전 (Curl)**

$\mathbf{F}=\langle P,Q,R\rangle$의 회전은 **벡터장**이다. $\partial_x=\partial/\partial x$로 줄여 쓰고 나머지 편미분도 같은 방식으로 쓴다.

$$
\begin{aligned}
\operatorname{curl}\mathbf{F}&=\nabla\times\mathbf{F}=\begin{vmatrix}\mathbf{i}&\mathbf{j}&\mathbf{k}\\ \partial_x&\partial_y&\partial_z\\P&Q&R\end{vmatrix} \\
  &=(R_y-Q_z)\mathbf{i}+(P_z-R_x)\mathbf{j}+(Q_x-P_y)\mathbf{k}.
\end{aligned}
$$

$f$가 연속인 2계 편도함수를 가지면 $\operatorname{curl}(\nabla f)=\mathbf{0}$이다. $\operatorname{curl}\mathbf{F}=\mathbf{0}$인 장을 비회전장(irrotational field)이라 한다.

**보존장 판정법**　$\mathbb{R}^3$ 전체를 포함해 $\mathbb{R}^3$의 어느 열린 단순연결 영역에서든 $C^1$ 벡터장이 보존적일 필요충분조건은 회전이 모든 점에서 0인 것이다.

**발산 (Divergence)**

발산은 스칼라장(scalar field)이다.

$$
\begin{aligned}
\operatorname{div} \mathbf{F} &= \nabla \cdot \mathbf{F} \\
  &= \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}
\end{aligned}
$$

$\mathbf{F}$의 성분이 연속인 2계 편도함수를 가지면 $\operatorname{div}(\operatorname{curl}\mathbf{F})=0$이다. $\operatorname{div}\mathbf{F}=0$인 속도장은 비압축성 흐름(incompressible flow)을 나타낸다.

**라플라스 연산자 (Laplace Operator)**

$$
\begin{aligned}
\nabla^2 f &= \operatorname{div}(\nabla f) \\
  &= \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2}
\end{aligned}
$$

**그린 정리의 벡터 형식 (Vector Forms of Green’s Theorem)**

평면 벡터장 $\mathbf{F}=\langle P,Q\rangle$의 회전은 $\langle P,Q,0\rangle$으로 확장하여 계산한다. $C=\partial D$가 양의 방향이고 $\mathbf{n}$이 바깥 단위법선벡터이면 접선 형식(tangential form)과 법선 형식(normal form)은 각각 다음과 같다.

$$
\begin{aligned}
\oint_C\mathbf{F}\cdot d\mathbf{r}&=\iint_D(\operatorname{curl}\mathbf{F})\cdot\mathbf{k}\,dA, \\
\oint_C\mathbf{F}\cdot\mathbf{n}\,ds&=\iint_D\operatorname{div}\mathbf{F}\,dA.
\end{aligned}
$$

### 9.2 대표 예제

#### 예제 1 · 회전을 이용한 보존장 판정

$\mathbf{F}(x, y, z) = y^2 z^3 \mathbf{i} + 2xyz^3 \mathbf{j} + 3xy^2 z^2 \mathbf{k}$가 보존적임을 보이고 퍼텐셜 함수 $f$를 구하시오.

**풀이**

$$
\begin{aligned}
\operatorname{curl}\mathbf{F} &=\begin{vmatrix}\mathbf{i}&\mathbf{j}&\mathbf{k}\\\partial_x&\partial_y&\partial_z\\y^2z^3&2xyz^3&3xy^2z^2\end{vmatrix} \\
  &=(6xyz^2-6xyz^2)\mathbf{i}-(3y^2z^2-3y^2z^2)\mathbf{j} \\
  &\quad +(2yz^3-2yz^3)\mathbf{k}=\mathbf{0}.
\end{aligned}
$$

정의역이 $\mathbb{R}^3$ 전체이고 $\operatorname{curl} \mathbf{F} = \mathbf{0}$이므로 보존적이다.

첫 번째 성분을 적분한 뒤 나머지 두 편도함수를 비교한다.

$$
\begin{aligned}
f_x&=y^2z^3,\qquad f=xy^2z^3+g(y,z), \\
f_y&=2xyz^3+g_y=2xyz^3,\qquad g_y=0,\quad g(y,z)=h(z), \\
f_z&=3xy^2z^2+h'(z)=3xy^2z^2,\qquad h'(z)=0, \\
f(x,y,z)&=xy^2z^3+K.
\end{aligned}
$$

#### 예제 2 · 주어진 벡터장이 다른 장의 회전일 수 있을까?

$\mathbf{F}(x,y,z)=xz\mathbf{i}+xyz\mathbf{j}-y^2\mathbf{k}$의 $\operatorname{div}\mathbf{F}$를 구하고, $\mathbf{F}=\operatorname{curl}\mathbf{G}$를 만족하면서 2계 편도함수가 연속인 벡터장 $\mathbf{G}$가 존재하지 않음을 보이시오.

**풀이**

$$
\begin{aligned}
\operatorname{div} \mathbf{F} &= \frac{\partial}{\partial x}(xz) + \frac{\partial}{\partial y}(xyz) + \frac{\partial}{\partial z}(-y^2) \\
  &= z(1+x) \not\equiv 0
\end{aligned}
$$

만약 $\mathbf{F} = \operatorname{curl} \mathbf{G}$라면 $\operatorname{div} \mathbf{F} = \operatorname{div}(\operatorname{curl} \mathbf{G}) = 0$이어야 하므로 모순이다. 따라서 그러한 $\mathbf{G}$는 존재하지 않는다.

### 9.3 더 생각해 보기 — 회전과 발산은 서로 독립적일까?

평면에서 $\mathbf{F}=(-y,x)$는 발산이 0이고 회전의 $z$성분은 2다. $\mathbf{G}=(x,y)$는 발산이 2이고 회전은 0이다. 단위원에서 첫 장은 접선 방향으로만 흐르고 둘째 장은 바깥으로만 흐른다. 예제 2의 $z(1+x)$는 일부 점에서 0이지만 $(0,0,1)$에서 1이므로 항등적으로 0일 수 없다.

---

## 10. §13.6 매개곡면과 넓이 (Parametric Surfaces and Their Areas)

### 10.1 핵심 개념

**매개곡면 (Parametric Surface)**

매개곡면 $S$는 영역 $D\subseteq\mathbb{R}^2$에서 정의된 다음 벡터함수가 그리는 곡면이다.

$$
\mathbf{r}(u,v)=x(u,v)\mathbf{i}+y(u,v)\mathbf{j}+z(u,v)\mathbf{k}.
$$

**주요 곡면의 매개화 (Common Parametrizations)**

**평면(plane)**　평면 위의 점 $\mathbf{r}_0$와 서로 평행하지 않은 두 방향벡터 $\mathbf{a},\mathbf{b}$를 사용한다.

$$
\mathbf{r}(u,v)=\mathbf{r}_0+u\mathbf{a}+v\mathbf{b}.
$$

**구면(sphere)**　$x^2+y^2+z^2=a^2$에서 $0\le\phi\le\pi$, $0\le\theta\le2\pi$로 둔다.

$$
\mathbf{r}(\phi,\theta)=\langle a\sin\phi\cos\theta,a\sin\phi\sin\theta,a\cos\phi\rangle.
$$

**원기둥(cylinder)**　$x^2+y^2=a^2$에서 $0\le\theta\le2\pi$로 두고 높이를 변화시킨다.

$$
\mathbf{r}(\theta,z)=\langle a\cos\theta,a\sin\theta,z\rangle.
$$

**그래프(graph)**　$z=f(x,y)$에서는 밑면의 좌표를 매개변수로 쓴다.

$$
\mathbf{r}(x,y)=\langle x,y,f(x,y)\rangle.
$$

**회전면(surface of revolution)**　$y=f(x)$를 $x$축 둘레로 $0\le\theta\le2\pi$만큼 회전시킨다.

$$
\mathbf{r}(x,\theta)=\langle x,f(x)\cos\theta,f(x)\sin\theta\rangle.
$$

**접평면 (Tangent Plane)**

$C^1$ 매개화에서 $\mathbf{r}_u$와 $\mathbf{r}_v$는 격자곡선의 접선벡터이다. $\mathbf{r}_u\times\mathbf{r}_v\ne\mathbf{0}$이면 그 점에서 곡면 조각은 매끄럽고 외적(cross product)은 접평면의 법선벡터이다.

**곡면의 넓이 (Surface Area)**

넓이가 0인 부분을 제외하고 곡면을 한 번씩 덮는 매개화에서는 다음이 성립한다.

$$
A(S)=\iint_D\|\mathbf{r}_u\times\mathbf{r}_v\|\,dA.
$$

그래프 $z=f(x,y)$에 적용하면 다음과 같다.

$$
A(S)=\iint_D\sqrt{1+\left(\frac{\partial z}{\partial x}\right)^2+\left(\frac{\partial z}{\partial y}\right)^2}\,dA.
$$

### 10.2 대표 예제

#### 예제 1 · 매개곡면의 접평면

매개방정식 $x = u^2, \; y = v^2, \; z = u + 2v$로 주어진 곡면 위의 점 $(1, 1, 3)$에서의 접평면의 방정식을 구하시오.

**풀이**

두 접선벡터가 $\mathbf{r}_u=2u\mathbf{i}+\mathbf{k},\ \mathbf{r}_v=2v\mathbf{j}+2\mathbf{k}$이므로 다음을 얻는다.

$$
\begin{aligned}
\mathbf{r}_u \times \mathbf{r}_v &= \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ 2u & 0 & 1 \\ 0 & 2v & 2 \end{vmatrix} \\
  &= -2v\mathbf{i} - 4u\mathbf{j} + 4uv\mathbf{k}
\end{aligned}
$$

점 $(1, 1, 3)$에 대응하는 매개변수는 $u = 1, \; v = 1$이므로 법선벡터는 $\langle -2, -4, 4 \rangle$이다.

따라서 접평면의 방정식은 다음과 같다.

$$
\begin{aligned}
-2(x-1)-4(y-1)+4(z-3)&=0, \\
x+2y-2z+3&=0.
\end{aligned}
$$

#### 예제 2 · 포물면의 넓이

평면 $z = 9$ 아래에 있는 포물면 $z = x^2 + y^2$ 부분의 넓이를 구하시오.

**풀이**

사영 영역 $D$는 원판 $x^2 + y^2 \le 9$이고, $z_x = 2x, \; z_y = 2y$이다.

$$
\begin{aligned}
A &= \iint_D \sqrt{1 + (2x)^2 + (2y)^2} \, dA \\
  &= \int_0^{2\pi} \int_0^3 \sqrt{1 + 4r^2} \, r \, dr \, d\theta \\
  &= 2\pi \left[ \frac{1}{8} \cdot \frac{2}{3} (1 + 4r^2)^{3/2} \right]_0^3 \\
  &= \frac{\pi}{6} (37\sqrt{37} - 1)
\end{aligned}
$$

### 10.3 더 생각해 보기 — 외적이 0이면 곡면이 뾰족할까?

구면의 극점에서는 $\mathbf{r}_\theta=\mathbf{0}$이지만 구면은 매끄럽다. 북극 근처에서는 $z=\sqrt{a^2-x^2-y^2}$로 바꿔 접평면 $z=a$를 얻는다. 면적을 구할 때는 경계 등 넓이가 0인 부분을 제외하고 곡면을 한 번씩 덮도록 범위를 정한다.

---

## 11. §13.7 면적분 (Surface Integrals)

### 11.1 핵심 개념

**스칼라 함수의 면적분 (Surface Integrals of Scalar Functions)**

영역 $D$ 위에서 매개화된 곡면 $\mathbf{r}(u,v)$의 넓이 요소에 함수값을 곱해 적분한다.

$$
\iint_S f(x,y,z)\,dS=\iint_D f(\mathbf{r}(u,v))\,\|\mathbf{r}_u\times\mathbf{r}_v\|\,dA.
$$

그래프 $z=g(x,y)$에서는 다음과 같다.

$$
\iint_S f(x,y,z)\,dS=\iint_D f(x,y,g(x,y))\sqrt{1+g_x^2+g_y^2}\,dA.
$$

**유향곡면 (Oriented Surface)**

연속인 단위법선벡터장(unit normal field)을 선택할 수 있으면 가향곡면(orientable surface)이고, 한 방향을 지정하면 유향곡면이다. 뫼비우스 띠는 비가향곡면(nonorientable surface)이다.

정칙 매개화(regular parametrization)가 정하는 단위법선벡터는 다음과 같다.

$$
\mathbf{n}=\frac{\mathbf{r}_u\times\mathbf{r}_v}{\|\mathbf{r}_u\times\mathbf{r}_v\|}.
$$

입체를 둘러싼 닫힌 곡면의 양의 방향은 바깥쪽(outward)이다.

**유량 적분 (Flux Integral)**

유향곡면을 통과하는 벡터장 $\mathbf{F}$의 유량(flux)은 법선 방향 성분의 면적분이다. 위에서 정한 법선 방향을 쓰면 다음과 같다.

$$
\begin{aligned}
\iint_S\mathbf{F}\cdot d\mathbf{S} &= \iint_S\mathbf{F}\cdot\mathbf{n}\,dS \\
  &= \iint_D\mathbf{F}(\mathbf{r}(u,v))\cdot(\mathbf{r}_u\times\mathbf{r}_v)\,dA
\end{aligned}
$$

위쪽 방향(upward orientation)의 그래프 $z=g(x,y)$에서는 $P,Q,R$을 $(x,y,g(x,y))$에서 계산한다.

$$
\iint_S\mathbf{F}\cdot d\mathbf{S}=\iint_D(-Pg_x-Qg_y+R)\,dA.
$$

> **주의**　아래쪽 방향에서는 유량에 $-1$을 곱한다. 방향을 바꿔도 스칼라 함수의 면적분은 변하지 않는다.

### 11.2 대표 예제

#### 예제 1 · 단위구면에서의 스칼라 함수 면적분

단위구면 $S\colon x^2 + y^2 + z^2 = 1$에 대하여 $\iint_S x^2 \, dS$를 계산하시오.

**풀이**

매개화 $\mathbf{r}(\phi,\theta)=\langle\sin\phi\cos\theta,\sin\phi\sin\theta,\cos\phi\rangle$에서 $\|\mathbf{r}_\phi\times\mathbf{r}_\theta\|=\sin\phi$이다.

$$
\begin{aligned}
\iint_S x^2 \, dS &= \int_0^{2\pi} \int_0^\pi (\sin\phi\cos\theta)^2 \sin\phi \, d\phi \, d\theta \\
  &= \left( \int_0^{2\pi} \cos^2\theta \, d\theta \right) \left( \int_0^\pi \sin^3\phi \, d\phi \right) \\
  &= \pi \cdot \left[ -\cos\phi + \frac{1}{3}\cos^3\phi \right]_0^\pi \\
  &= \pi \cdot \frac{4}{3} = \frac{4\pi}{3}
\end{aligned}
$$

#### 예제 2 · 닫힌 곡면을 통과하는 바깥 유량

$\mathbf{F}(x, y, z) = y\mathbf{i} + x\mathbf{j} + z\mathbf{k}$이고 $S$가 포물면 $z = 1 - x^2 - y^2$과 평면 $z = 0$으로 둘러싸인 입체의 경계곡면(양의 방향)일 때, $\iint_S \mathbf{F} \cdot d\mathbf{S}$를 구하시오.

**풀이**

경계곡면 $S=S_1\cup S_2$를 포물면 윗면 $S_1$과 밑면 원판 $S_2$로 나눈다.

**윗면**　$S_1$에서는 법선이 위쪽을 향한다. $g(x,y)=1-x^2-y^2$이고 $g_x=-2x,\ g_y=-2y$이다. 사영 영역은 $D=\{(x,y)\mid x^2+y^2\le1\}$이다.

$$
\begin{aligned}
\iint_{S_1} \mathbf{F} \cdot d\mathbf{S} &= \iint_D [-y(-2x) - x(-2y) + (1 - x^2 - y^2)] \, dA \\
  &= \iint_D (1 + 4xy - x^2 - y^2) \, dA \\
  &= \int_0^{2\pi} \int_0^1 (1 + 4r^2\cos\theta\sin\theta - r^2) \, r \, dr \, d\theta \\
  &= \int_0^{2\pi} \left( \frac{1}{4} + \cos\theta\sin\theta \right) d\theta \\
  &= \frac{\pi}{2}
\end{aligned}
$$

**밑면**　$S_2$에서는 $\mathbf{n}=-\mathbf{k}$이고 $z=0$이므로 다음과 같다.

$$
\begin{aligned}
\iint_{S_2}\mathbf{F}\cdot(-\mathbf{k})\,dS &= \iint_D(-z)\,dA = 0
\end{aligned}
$$

따라서 전체 유량은 $\frac{\pi}{2} + 0 = \frac{\pi}{2}$이다.

### 11.3 더 생각해 보기 — 유량에서 왜 제곱근이 사라질까?

위쪽 그래프의 법선벡터를 $\mathbf{N}=(-g_x,-g_y,1)$로 두면 $\mathbf{n}=\mathbf{N}/\|\mathbf{N}\|$, $dS=\|\mathbf{N}\|dA$이므로 $\mathbf{n}\,dS=\mathbf{N}\,dA$이다. 여기에 제곱근을 다시 곱하면 면적 보정이 중복된다. $P,Q,R$에는 모두 $z=g(x,y)$를 대입한다.

**예제 1 검산**　대칭성으로 $x^2,y^2,z^2$의 면적분은 같다. 합은 단위구면의 넓이 $4\pi$이므로 각각 $4\pi/3$이다.

---

## 12. §13.8 스토크스 정리 (Stokes’ Theorem)

### 12.1 핵심 개념

**스토크스 정리 (Stokes’ Theorem)**

$S$가 유향이고 조각별로 매끄러운 곡면이며 $C=\partial S$가 양의 방향을 갖는 경계곡선이라 하자. 벡터장 $\mathbf{F}$가 곡면을 포함하는 열린 집합에서 연속인 1계 편도함수를 가지면 다음이 성립한다.

$$
\oint_C\mathbf{F}\cdot d\mathbf{r}=\iint_S(\nabla\times\mathbf{F})\cdot d\mathbf{S}.
$$

**오른손 법칙(right-hand rule)**　머리가 법선벡터 $\mathbf{n}$ 방향을 향하도록 경계곡선을 따라 걸을 때 곡면이 왼쪽에 놓이는 방향이 양의 방향이다.

$xy$평면 위의 영역에서 $\mathbf{n}=\mathbf{k}$로 택하면 스토크스 정리는 그린 정리의 접선 형식과 일치한다.

**유향 경계가 같은 곡면 (Surfaces with the Same Oriented Boundary)**

두 곡면 $S_1$과 $S_2$가 공통 경계곡선 $C$에 같은 방향을 유도하고 각각 정리의 가정을 만족하면 다음이 성립한다.

$$
\begin{aligned}
\iint_{S_1}(\nabla\times\mathbf{F})\cdot d\mathbf{S} &= \oint_C\mathbf{F}\cdot d\mathbf{r} \\
  &= \iint_{S_2}(\nabla\times\mathbf{F})\cdot d\mathbf{S}
\end{aligned}
$$

**순환 (Circulation)**

유체의 속도장 $\mathbf{v}$에 대해 닫힌 곡선을 따른 순환은 $\oint_C\mathbf{v}\cdot d\mathbf{r}$이다. 점 $P_0$에서 회전의 법선 성분 $(\nabla\times\mathbf{v})(P_0)\cdot\mathbf{n}(P_0)$은 접평면에서 작은 고리를 그 점으로 줄일 때 단위 넓이당 순환의 극한이다.

### 12.2 대표 예제

#### 예제 1 · 선적분을 면적분으로 변환

$\mathbf{F}(x, y, z) = -y^2\mathbf{i} + x\mathbf{j} + z^2\mathbf{k}$이고 $C$가 평면 $y + z = 2$와 원기둥 $x^2 + y^2 = 1$의 교선(위에서 볼 때 반시계 방향)일 때, $\int_C \mathbf{F} \cdot d\mathbf{r}$를 구하시오.

**풀이**

$\operatorname{curl} \mathbf{F} = (1 + 2y)\mathbf{k}$이다. $C$를 경계로 하는 평면 $z = 2 - y$ 위의 타원 영역 $S$를 위쪽 방향으로 택하면 사영 $D$는 단위 원판 $x^2 + y^2 \le 1$이다.

위쪽 벡터 넓이 요소는 $d\mathbf{S}=\langle 0,1,1\rangle\,dA$이다. 회전이 수직 방향이므로 내적을 취하면 수직 성분만 남는다.

$$
\begin{aligned}
\int_C \mathbf{F} \cdot d\mathbf{r} &= \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} \\
  &= \iint_D (1 + 2y) \, dA \\
  &= \int_0^{2\pi} \int_0^1 (1 + 2r\sin\theta) \, r \, dr \, d\theta \\
  &= \int_0^{2\pi} \left( \frac{1}{2} + \frac{2}{3}\sin\theta \right) d\theta = \pi
\end{aligned}
$$

#### 예제 2 · 면적분을 선적분으로 변환

$\mathbf{F}(x, y, z) = xz\mathbf{i} + yz\mathbf{j} + xy\mathbf{k}$이고 $S$가 구 $x^2 + y^2 + z^2 = 4$ 중에서 원기둥 $x^2 + y^2 = 1$ 내부 및 $xy$평면 위에 있는 부분(위쪽 방향)일 때, $\iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S}$를 구하시오.

**풀이**

경계곡선 $C$는 $x^2 + y^2 = 1, \; z = \sqrt{3}$인 원이다. 위에서 볼 때 반시계 방향이 되도록 $\mathbf{r}(t) = \cos t\mathbf{i} + \sin t\mathbf{j} + \sqrt{3}\mathbf{k} \; (0 \le t \le 2\pi)$로 매개화한다.

매개함수를 미분하고 원 위에서 벡터장의 값을 구한다.

$$
\begin{aligned}
\mathbf{r}'(t)&=-\sin t\,\mathbf{i}+\cos t\,\mathbf{j}, \\
\mathbf{F}(\mathbf{r}(t))&=\sqrt{3}\cos t\,\mathbf{i}+\sqrt{3}\sin t\,\mathbf{j}+\cos t\sin t\,\mathbf{k}.
\end{aligned}
$$

$$
\begin{aligned}
\iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} &= \int_C \mathbf{F} \cdot d\mathbf{r} \\
  &= \int_0^{2\pi} (-\sqrt{3}\cos t\sin t + \sqrt{3}\sin t\cos t) \, dt = 0
\end{aligned}
$$

### 12.3 더 생각해 보기 — 구면을 원판으로 바꿔도 될까?

예제 2에서는 같은 경계와 방향을 갖는 $z=\sqrt{3}$의 원판을 쓸 수 있다. $\mathbf{F}$가 매끄럽고 $(\nabla\times\mathbf{F})_z=\partial_x(yz)-\partial_y(xz)=0$이므로 바로 답이 0이다. $z=0$의 원판은 경계의 높이가 달라 쓸 수 없다. 일반적인 $\mathbf{F}$ 자체의 유량은 경계가 같아도 달라질 수 있다.

---

## 13. §13.9 발산 정리 (The Divergence Theorem)

### 13.1 핵심 개념

**발산 정리(Divergence Theorem) 또는 가우스 정리(Gauss’s Theorem)**

$E$가 유계 입체영역이고 $S=\partial E$가 바깥 방향을 갖는 조각별로 매끄러운 경계곡면이라 하자. $\mathbf{F}$가 입체와 그 경계를 포함하는 열린 집합에서 연속인 1계 편도함수를 가지면 다음이 성립한다.

$$
\iint_S \mathbf{F} \cdot d\mathbf{S} = \iiint_E \operatorname{div} \mathbf{F} \, dV
$$

닫힌 곡면을 통과하는 총 바깥 유량은 내부 입체에서 발산을 적분한 값과 같다.

**원천과 싱크 (Sources and Sinks)**

- $\operatorname{div}\mathbf{F}(P)>0$이면 $P$ 주변의 작은 영역에서 순유량이 바깥으로 나간다. 이런 점을 원천(source)이라 한다.

- $\operatorname{div}\mathbf{F}(P)<0$이면 $P$ 주변의 작은 영역에서 순유량이 안으로 들어온다. 이런 점을 싱크(sink)라 한다.

**미적분학의 기본정리와 그 확장 (Fundamental Theorems of Calculus)**

각 정리는 영역에서 도함수를 적분한 값을 경계에서의 함수값이나 적분과 연결한다. 여기서 $A=\mathbf{r}(a)$와 $B=\mathbf{r}(b)$는 경로의 시점과 종점이다.

| 정리 | 공식 |
|----------------------------|-------------------------------------------------|
| 미적분학의 기본정리 | $\int_a^b F'(x)\,dx=F(b)-F(a)$ |
| 선적분의 기본정리 | $\int_C\nabla f\cdot d\mathbf{r}=f(B)-f(A)$ |
| 그린 정리 | $\iint_D(Q_x-P_y)\,dA=\oint_C(P\,dx+Q\,dy)$ |
| 스토크스 정리 | $\iint_S(\nabla\times\mathbf{F})\cdot d\mathbf{S}=\oint_C\mathbf{F}\cdot d\mathbf{r}$ |
| 발산 정리 | $\iiint_E\nabla\cdot\mathbf{F}\,dV=\iint_S\mathbf{F}\cdot d\mathbf{S}$ |

### 13.2 대표 예제

#### 예제 1 · 단위구면을 통과하는 유량

벡터장 $\mathbf{F}(x,y,z)=z\mathbf{i}+y\mathbf{j}+x\mathbf{k}$가 단위구면 $S\colon x^2+y^2+z^2=1$을 통과하는 바깥 유량을 구하시오.

**풀이**

$\operatorname{div} \mathbf{F} = \frac{\partial}{\partial x}(z) + \frac{\partial}{\partial y}(y) + \frac{\partial}{\partial z}(x) = 1$이다.

단위구 $B$에 발산 정리를 적용한다.

$$
\begin{aligned}
\iint_S \mathbf{F} \cdot d\mathbf{S} &= \iiint_B 1 \, dV = V(B) = \frac{4\pi}{3}
\end{aligned}
$$

#### 예제 2 · 조각별로 매끄러운 경계곡면의 유량

$\mathbf{F}(x, y, z) = xy\mathbf{i} + (y^2 + e^{xz^2})\mathbf{j} + \sin(xy)\mathbf{k}$이고 $S$가 포물기둥 $z = 1 - x^2$과 세 평면 $z = 0, \; y = 0, \; y + z = 2$로 둘러싸인 입체 $E$의 경계곡면일 때, $\iint_S \mathbf{F} \cdot d\mathbf{S}$를 구하시오.

**풀이**

$\operatorname{div} \mathbf{F} = y + 2y + 0 = 3y$이다.

$E$를 제3형 영역으로 나타낸다. $y$에 대해 먼저 적분하도록 범위를 정하면 다음과 같다.

$$
-1\le x\le1,\qquad 0\le z\le1-x^2,\qquad 0\le y\le2-z.
$$

$$
\begin{aligned}
\iint_S \mathbf{F} \cdot d\mathbf{S} &= \iiint_E 3y \, dV \\
  &= 3 \int_{-1}^1 \int_0^{1-x^2} \int_0^{2-z} y \, dy \, dz \, dx \\
  &= 3 \int_{-1}^1 \int_0^{1-x^2} \frac{(2 - z)^2}{2} \, dz \, dx \\
  &= \frac{3}{2} \int_{-1}^1 \left[ -\frac{(2 - z)^3}{3} \right]_0^{1-x^2} dx
\end{aligned}
$$

남은 피적분함수는 짝함수이므로 구간의 절반에서 적분할 수 있다.

$$
\begin{aligned}
\iint_S\mathbf{F}\cdot d\mathbf{S} &= -\frac{1}{2}\int_{-1}^1\left[(x^2+1)^3-8\right]\,dx \\
  &= -\int_0^1(x^6+3x^4+3x^2-7)\,dx \\
  &= -\left[\frac{x^7}{7}+\frac{3x^5}{5}+x^3-7x\right]_0^1 = \frac{184}{35}
\end{aligned}
$$

### 13.3 더 생각해 보기 — 열린 면에 뚜껑을 붙이면 어떤 부호일까?

윗반구면 $S$와 밑판 $D$로 단위 반구를 닫고 $\mathbf{F}=(0,0,z+1)$의 바깥 유량을 구하자. 발산이 1이므로 전체 유량은 반구 부피 $2\pi/3$이다. 밑판의 바깥 법선은 $-\mathbf{k}$이므로 밑판 유량은 $-\pi$다. 따라서 윗반구면 유량은 $2\pi/3-(-\pi)=5\pi/3$이다.

> **주의**　$\mathbf{F}=\mathbf{r}/\|\mathbf{r}\|^3$은 원점 밖에서 발산이 0이다. 단위구면에서는 바깥 단위법선과 같아 유량이 $4\pi$이다. 내부 원점에서 정의되지 않으므로 구 전체에 발산 정리를 적용할 수 없다. 작은 구를 도려내면 안쪽 경계의 바깥 법선은 원점을 향한다.

---

## 14. 자가 점검 문제와 풀이

먼저 풀이에 쓸 좌표계나 정리를 적어 보자. 방향이 주어진 경우에는 방향을 바꾸면 답이 어떻게 달라질지 예상해 보자.

1. $x^2+y^2\le 4y$인 원판을 극좌표로 나타내고 넓이를 구하라.

2. $x^2+y^2+z^2\le4$이고 $z\ge\sqrt{x^2+y^2}$인 입체의 부피를 구하라.

3. $\mathbf{F}=(2xy,x^2+2y)$가 $(0,0)$에서 $(2,1)$까지 매끄러운 경로를 따라 한 일을 구하라.

4. $\mathbf{F}=(-y,x)$에 대해 반지름 2인 원점 중심의 원을 시계 방향으로 한 바퀴 돌 때 순환과 원의 바깥쪽 유량을 각각 구하라.

5. $z=4-x^2-y^2$ 중 $z\ge0$인 곡면을 위쪽으로 통과하는 $\mathbf{F}=(x,y,z)$의 유량을 구하라.

### 정답과 풀이

#### 1. 원판의 넓이

$r^2\le4r\sin\theta$에서 $0\le\theta\le\pi$, $0\le r\le4\sin\theta$를 얻는다. 따라서 넓이는 다음과 같다.

$$
\begin{aligned}
A &= \frac{1}{2}\int_0^\pi(4\sin\theta)^2\,d\theta \\
  &= 8\int_0^\pi\sin^2\theta\,d\theta = 4\pi
\end{aligned}
$$

중심이 $(0,2)$이고 반지름이 2인 원판이라는 점으로도 확인할 수 있다.

#### 2. 원뿔 위쪽 입체의 부피

구의 중심이 원점이므로 $0\le\rho\le2$이고, 원뿔 위쪽에서 $0\le\phi\le\pi/4$이다.

$$
\begin{aligned}
V &= 2\pi\int_0^{\pi/4}\sin\phi\,d\phi\int_0^2\rho^2\,d\rho \\
  &= 2\pi\left(1-\frac{1}{\sqrt{2}}\right)\frac{8}{3} \\
  &= \frac{16\pi}{3}\left(1-\frac{1}{\sqrt{2}}\right)
\end{aligned}
$$

#### 3. 보존장에서의 일

$f_x=2xy$에서 $f=x^2y+g(y)$를 얻는다. 두 번째 성분과 비교하면 $g'(y)=2y$이므로 $f=x^2y+y^2$로 택한다.

$$
W=f(2,1)-f(0,0)=4+1=5.
$$

#### 4. 순환과 바깥 유량

그린 정리에 따르면 반시계 방향의 순환은 $(Q_x-P_y)\cdot4\pi=8\pi$이다. 방향을 뒤집으면 시계 방향의 순환은 $-8\pi$이다. 원 위에서 벡터장은 항상 접선과 평행하므로 바깥 법선 성분과 바깥 유량은 모두 $0$이다.

#### 5. 포물면을 통과하는 위쪽 유량

$z=0$인 밑판을 붙여 곡면을 닫는다. 밑판에서는 $-z=0$이므로 밑판 유량이 0이다. 발산은 3이고 부피는 다음과 같다.

$$
V=2\pi\int_0^2(4-r^2)r\,dr=8\pi.
$$

발산 정리로 구한 위쪽 유량은 $3V=24\pi$이다. 직접 검산하려면 포물면 위에서 $\mathbf{F}\cdot\langle 2x,2y,1\rangle=4+r^2$임을 이용한다.

$$
\iint_S\mathbf{F}\cdot d\mathbf{S}=2\pi\int_0^2(4+r^2)r\,dr=24\pi.
$$
