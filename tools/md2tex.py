#!/usr/bin/env python3
"""Convert source/Cal2finalnote_EN_KO.md into the per-unit LaTeX files in en/ and ko/.

All mathematics is copied verbatim from the Markdown source.  The converter only
adds structure (units, boxes, example environments, figures) and boxes final
answers.  A short list of explicit overrides (OVERRIDES below) records every
hand edit so the build is reproducible.

Usage:  python3 tools/md2tex.py      (run from the project root)
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'source' / 'Cal2finalnote_EN_KO.md'

# ---------------------------------------------------------------------------
# Classification of concept headings (keyed by English name, parentheses removed)
# ---------------------------------------------------------------------------
CONCEPT_TYPE = {
    'Polar and Cartesian Coordinates': 'def', 'Polar Rectangle': 'def',
    'General Polar Regions': 'def',
    'Fubini’s Theorem': 'thm', 'Projections of a Solid': 'plain',
    'Type 1': 'sub', 'Type 2': 'sub', 'Type 3': 'sub',
    'Cylindrical Coordinates': 'def', 'Common Surfaces': 'plain',
    'Triple Integration': 'plain',
    'Spherical Coordinates': 'def', 'Integration over a Spherical Wedge': 'plain',
    'Vector Field': 'def', 'Gradient Vector Field': 'def',
    'Conservative Vector Field': 'def',
    'Line Integrals with Respect to Arc Length': 'def',
    'Line Integrals with Respect to Coordinates': 'def',
    'Orientation': 'plain', 'Work Done by a Vector Field': 'def',
    'Fundamental Theorem for Line Integrals': 'thm', 'Path Independence': 'def',
    'Test for a Conservative Field in the Plane': 'thm',
    'Conservation of Energy': 'thm',
    'Positive Orientation': 'def', 'Green’s Theorem': 'thm', 'Area Formulas': 'plain',
    'The Del Operator': 'def', 'Curl': 'def', 'Divergence': 'def',
    'Laplace Operator': 'def', 'Vector Forms of Green’s Theorem': 'thm',
    'Parametric Surface': 'def', 'Common Parametrizations': 'plain',
    'Tangent Plane': 'def', 'Surface Area': 'def',
    'Surface Integrals of Scalar Functions': 'def', 'Oriented Surface': 'def',
    'Flux Integral': 'def',
    'Stokes’ Theorem': 'thm', 'Surfaces with the Same Oriented Boundary': 'thm',
    'Circulation': 'def',
    'Divergence Theorem': 'thm', 'Sources and Sinks': 'def',
    'Fundamental Theorems of Calculus': 'plain',
}
# theorems whose statement is split into hypotheses / conclusion
HYP_CONC = {'Fubini’s Theorem', 'Fundamental Theorem for Line Integrals',
            'Green’s Theorem', 'Stokes’ Theorem', 'Divergence Theorem',
            'Surfaces with the Same Oriented Boundary'}

# displays that are always framed as key formulas (substring of the display)
FORCE_KEY = [
    r'\int_C f\,ds&=\int_a^b f(\mathbf{r}(t))',
    r'\int_C (P\,dx+Q\,dy+R\,dz)=\int_a^b',
    r'\int_C \mathbf{F}\cdot d\mathbf{r} &= \int_a^b\mathbf{F}(\mathbf{r}(t))',
    r'\iiint_E f\,dV &=\int_\alpha^\beta',
    r'\widetilde f(\rho,\theta,\phi)&=',
    r'\operatorname{curl}\mathbf{F}&=\nabla\times\mathbf{F}',
    r'A(S)=\iint_D\|\mathbf{r}_u\times\mathbf{r}_v\|\,dA',
    r'A(S)=\iint_D\sqrt{1+',
    r'\iint_S f(x,y,z)\,dS=\iint_D f(\mathbf{r}(u,v))',
    r'\iint_S f(x,y,z)\,dS=\iint_D f(x,y,g(x,y))',
    r'\iint_S\mathbf{F}\cdot d\mathbf{S} &= \iint_S\mathbf{F}\cdot\mathbf{n}\,dS',
    r'\iint_S\mathbf{F}\cdot d\mathbf{S}=\iint_D(-Pg_x-Qg_y+R)\,dA',
    r'A(D)=\oint_C x\,dy',
    r'\operatorname{div} \mathbf{F} &= \nabla \cdot \mathbf{F}',
    r'\oint_C\mathbf{F}\cdot d\mathbf{r}&=\iint_D(\operatorname{curl}',
]
NEVER_KEY = [r'\nabla=\mathbf{i}\frac']

# examples whose final answer is boxed by hand (see OVERRIDES)
NO_AUTOBOX = {'7.2', '9.2', '10.1', '11.2', 'P4'}

# ---------------------------------------------------------------------------
# Figures: (unit, anchor) -> list of (file, caption_en, caption_ko)
# anchors: 'end_concepts', 'after_problem:k', 'end_example:k', 'in_think',
#          'before:<concept key>'
# ---------------------------------------------------------------------------
FIGS = {
 (1, 'before:General Polar Regions'): [('fig-polar-basics',
   r'Polar coordinates. (a) A point is located by its distance $r$ from the origin and the angle $\theta$ measured counterclockwise from the positive $x$-axis. (b) A small polar rectangle has sides $dr$ and $r\,d\theta$, so $dA\approx r\,dr\,d\theta$.',
   r'극좌표. (a) 점은 원점까지의 거리 $r$와 양의 $x$축에서 반시계 방향으로 잰 각 $\theta$로 정해진다. (b) 작은 극직사각형의 두 변은 $dr$과 $r\,d\theta$이므로 $dA\approx r\,dr\,d\theta$이다.')],
 (1, 'after_problem:2'): [('fig-polar-offcenter',
   r'The base of Example 1.2. The circle $(x-1)^2+y^2=1$ passes through the origin. Each ray with $-\pi/2\le\theta\le\pi/2$ enters the disk at $r=0$ and leaves at $r=2\cos\theta$.',
   r'예제 1.2의 밑면. 원 $(x-1)^2+y^2=1$은 원점을 지난다. $-\pi/2\le\theta\le\pi/2$인 각 반직선은 $r=0$에서 원판에 들어가 $r=2\cos\theta$에서 나간다.')],
 (2, 'end_concepts'): [('fig-triple-types',
   r'One solid, three descriptions. The tetrahedron $x,y,z\ge0,\ x+y+z\le1$ projected onto (a) the $xy$-plane (Type 1: integrate $dz$ first), (b) the $yz$-plane (Type 2: $dx$ first), and (c) the $xz$-plane (Type 3: $dy$ first). The arrow shows the direction of the innermost integration, from the lower surface $u_1$ to the upper surface $u_2$.',
   r'하나의 입체를 세 가지로 기술하기. 사면체 $x,y,z\ge0,\ x+y+z\le1$을 (a) $xy$평면(제1형: $dz$ 먼저), (b) $yz$평면(제2형: $dx$ 먼저), (c) $xz$평면(제3형: $dy$ 먼저)에 사영한 그림이다. 화살표는 가장 안쪽 적분의 방향, 즉 아래 경계면 $u_1$에서 위 경계면 $u_2$로 가는 방향을 나타낸다.')],
 (2, 'after_problem:2'): [('fig-triple-paraboloid-y',
   r'Example 2.2 as a Type 3 solid. For each point of the disk $D_3$ in the $xz$-plane, $y$ runs from the paraboloid $y=x^2+z^2$ to the plane $y=4$.',
   r'제3형 입체로 본 예제 2.2. $xz$평면의 원판 $D_3$의 각 점에서 $y$는 포물면 $y=x^2+z^2$에서 평면 $y=4$까지 변한다.')],
 (3, 'before:Common Surfaces'): [('fig-cyl-coords',
   r'Cylindrical coordinates $(r,\theta,z)$: polar coordinates of the shadow $(x,y,0)$ in the $xy$-plane together with the height $z$. The volume element is a curved box with edges $dr$, $r\,d\theta$, $dz$.',
   r'원기둥좌표 $(r,\theta,z)$: $xy$평면에 내린 그림자 $(x,y,0)$의 극좌표와 높이 $z$를 함께 쓴다. 부피 요소는 세 변이 $dr$, $r\,d\theta$, $dz$인 휘어진 상자이다.')],
 (3, 'after_problem:1'): [('fig-cyl-cone',
   r'The solid of Example 3.1: above the cone $z=r$ and below the plane $z=2$, inside the cylinder $r=2$. The right panel is the cross section in a half-plane $\theta=\text{const}$, where the bounds $0\le r\le2$, $r\le z\le2$ can be read off directly.',
   r'예제 3.1의 입체: 원뿔 $z=r$ 위, 평면 $z=2$ 아래, 원기둥 $r=2$ 안쪽. 오른쪽은 반평면 $\theta=\text{const}$에서의 단면으로, 범위 $0\le r\le2$, $r\le z\le2$를 바로 읽을 수 있다.')],
 (4, 'before:Common Surfaces'): [('fig-sph-coords',
   r'Spherical coordinates. $\rho=|OP|$, $\phi$ is the angle from the positive $z$-axis to $OP$ ($0\le\phi\le\pi$), and $\theta$ is the same azimuthal angle as in cylindrical coordinates. The distance to the $z$-axis is $r=\rho\sin\phi$ and the height is $z=\rho\cos\phi$.',
   r'구면좌표. $\rho=|OP|$, $\phi$는 양의 $z$축에서 $OP$까지의 각($0\le\phi\le\pi$), $\theta$는 원기둥좌표와 같은 방위각이다. $z$축까지의 거리는 $r=\rho\sin\phi$, 높이는 $z=\rho\cos\phi$이다.')],
 (4, 'before:Integration over a Spherical Wedge'): [('fig-sph-element',
   r'The spherical volume element. Its edges are $d\rho$ (radial), $\rho\,d\phi$ (along a meridian) and $\rho\sin\phi\,d\theta$ (along a circle of latitude of radius $r=\rho\sin\phi$), so $dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$.',
   r'구면좌표의 부피 요소. 세 변은 $d\rho$(반지름 방향), $\rho\,d\phi$(경선 방향), $\rho\sin\phi\,d\theta$(반지름이 $r=\rho\sin\phi$인 위도원 방향)이므로 $dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$이다.')],
 (4, 'after_problem:2'): [('fig-sph-icecream',
   r'Cross section of Example 4.2 in the half-plane $\theta=0$ (horizontal axis $r$, vertical axis $z$). The sphere $x^2+y^2+(z-\tfrac12)^2=\tfrac14$ is $\rho=\cos\phi$, and the cone $z=r$ is $\phi=\pi/4$. A ray at angle $\phi$ runs from $\rho=0$ to $\rho=\cos\phi$.',
   r'반평면 $\theta=0$에서 본 예제 4.2의 단면(가로축 $r$, 세로축 $z$). 구 $x^2+y^2+(z-\tfrac12)^2=\tfrac14$은 $\rho=\cos\phi$이고 원뿔 $z=r$은 $\phi=\pi/4$이다. 각 $\phi$인 반직선은 $\rho=0$에서 $\rho=\cos\phi$까지 간다.')],
 (5, 'end_concepts'): [('fig-fields-rot-rad',
   r'Two basic planar fields. (a) The rotating field $\mathbf{F}=(-y,x)$ is tangent to circles about the origin. (b) The radial field $\mathbf{G}=(x,y)$ points directly away from the origin. Arrows are drawn at a reduced common scale.',
   r'기본적인 두 평면 벡터장. (a) 회전하는 장 $\mathbf{F}=(-y,x)$는 원점을 중심으로 하는 원에 접한다. (b) 방사형 장 $\mathbf{G}=(x,y)$는 원점에서 곧장 멀어지는 방향이다. 화살표는 같은 비율로 축소하여 그렸다.')],
 (5, 'after_problem:1'): [('fig-gradient-contours',
   r'Level curves $f(x,y)=x^2y-y^3=c$ for $c=0,\pm\tfrac12,\pm1,\pm2$ and gradient vectors (scaled by $\tfrac14$). Each gradient is perpendicular to the level curve through its base point. At $(1,1)$, $\nabla f=\langle2,-2\rangle$ and the tangent direction is $\langle1,1\rangle$.',
   r'등위곡선 $f(x,y)=x^2y-y^3=c$ ($c=0,\pm\tfrac12,\pm1,\pm2$)와 기울기 벡터($\tfrac14$로 축소). 각 기울기 벡터는 시작점을 지나는 등위곡선에 수직이다. $(1,1)$에서 $\nabla f=\langle2,-2\rangle$이고 접선 방향은 $\langle1,1\rangle$이다.')],
 (6, 'end_concepts'): [('fig-line-integral',
   r"(a) The velocity $\mathbf{r}'(t)$ is tangent to $C$ and points in the direction of motion; $\mathbf{T}=\mathbf{r}'/\|\mathbf{r}'\|$. (b) The vector $d\mathbf{r}=\mathbf{r}'(t)\,dt$ is a small directed displacement, while $ds=\|d\mathbf{r}\|$ is its length. Work adds up the tangential components $\mathbf{F}\cdot\mathbf{T}\,ds=\mathbf{F}\cdot d\mathbf{r}$.",
   r"(a) 속도 $\mathbf{r}'(t)$는 $C$에 접하고 진행 방향을 가리킨다. $\mathbf{T}=\mathbf{r}'/\|\mathbf{r}'\|$이다. (b) $d\mathbf{r}=\mathbf{r}'(t)\,dt$는 방향을 가진 작은 변위이고 $ds=\|d\mathbf{r}\|$는 그 길이이다. 일은 접선 성분 $\mathbf{F}\cdot\mathbf{T}\,ds=\mathbf{F}\cdot d\mathbf{r}$를 더한 것이다.")],
 (8, 'end_concepts'): [('fig-green-orientation',
   r'Positive orientation keeps the region on the left. (a) A simple region: the boundary is traversed counterclockwise. (b) A region with a hole (Example 8.2): the outer curve $C$ is counterclockwise and the inner circle is traversed clockwise, i.e.\ $\partial D=C\cup(-C^{\prime})$.',
   r'양의 방향은 영역을 왼쪽에 둔다. (a) 단순한 영역: 경계를 반시계 방향으로 돈다. (b) 구멍이 있는 영역(예제 8.2): 바깥 곡선 $C$는 반시계 방향, 안쪽 원은 시계 방향으로 돈다. 즉 $\partial D=C\cup(-C^{\prime})$이다.')],
 (9, 'end_concepts'): [('fig-curl-div',
   r'Rotation, source, sink. (a) $(-y,x)$: $\operatorname{div}=0$, $(\operatorname{curl})_z=2$; a small paddle wheel spins counterclockwise. (b) $(x,y)$: $\operatorname{div}=2>0$, $\operatorname{curl}=\mathbf{0}$; net flow leaves every small circle (source). (c) $(-x,-y)$: $\operatorname{div}=-2<0$, $\operatorname{curl}=\mathbf{0}$; net flow enters (sink).',
   r'회전, 원천, 싱크. (a) $(-y,x)$: $\operatorname{div}=0$, $(\operatorname{curl})_z=2$이며 작은 바람개비가 반시계 방향으로 돈다. (b) $(x,y)$: $\operatorname{div}=2>0$, $\operatorname{curl}=\mathbf{0}$이며 작은 원마다 알짜 흐름이 나간다(원천). (c) $(-x,-y)$: $\operatorname{div}=-2<0$, $\operatorname{curl}=\mathbf{0}$이며 알짜 흐름이 들어온다(싱크).')],
 (10, 'before:Surface Area'): [('fig-param-surface',
   r'A parametrization maps a small rectangle $du\times dv$ in $D$ to a small curved patch. The tangent vectors $\mathbf{r}_u\,du$ and $\mathbf{r}_v\,dv$ span a parallelogram of area $\|\mathbf{r}_u\times\mathbf{r}_v\|\,du\,dv$, and $\mathbf{r}_u\times\mathbf{r}_v$ is normal to the surface (right-hand rule: $\mathbf{r}_u$, then $\mathbf{r}_v$).',
   r'매개화는 $D$의 작은 직사각형 $du\times dv$를 곡면의 작은 조각으로 보낸다. 접선벡터 $\mathbf{r}_u\,du$와 $\mathbf{r}_v\,dv$가 만드는 평행사변형의 넓이는 $\|\mathbf{r}_u\times\mathbf{r}_v\|\,du\,dv$이고 $\mathbf{r}_u\times\mathbf{r}_v$는 곡면의 법선이다(오른손 법칙: $\mathbf{r}_u$ 다음 $\mathbf{r}_v$).')],
 (11, 'before:Flux Integral'): [('fig-up-down-normals',
   r'Two orientations of the graph $z=g(x,y)$. (a) Upward: $\mathbf{N}=\langle-g_x,-g_y,1\rangle$ has positive $\mathbf{k}$-component. (b) Downward: $-\mathbf{N}$. Reversing the orientation changes the sign of the flux but not the value of $\iint_S f\,dS$.',
   r'그래프 $z=g(x,y)$의 두 방향. (a) 위쪽: $\mathbf{N}=\langle-g_x,-g_y,1\rangle$의 $\mathbf{k}$성분이 양수이다. (b) 아래쪽: $-\mathbf{N}$. 방향을 바꾸면 유량의 부호는 바뀌지만 $\iint_S f\,dS$의 값은 그대로이다.')],
 (11, 'after_problem:2'): [('fig-closed-paraboloid',
   r'The closed surface of Example 11.2. The outward normal points up and away on the paraboloid $S_1$ and straight down, $\mathbf{n}=-\mathbf{k}$, on the base disk $S_2$.',
   r'예제 11.2의 닫힌 곡면. 바깥 법선은 포물면 $S_1$에서는 위쪽 바깥을, 밑면 원판 $S_2$에서는 아래쪽 $\mathbf{n}=-\mathbf{k}$를 향한다.')],
 (12, 'end_concepts'): [('fig-stokes',
   r'(a) Right-hand rule: with the thumb along $\mathbf{n}$, the fingers curl in the positive direction of $C=\partial S$; walking that way with your head along $\mathbf{n}$, the surface is on your left. (b) Example 12.2: the spherical cap and the disk at $z=\sqrt3$ share the oriented boundary $C$, so they have the same curl flux. The disk at $z=0$ has a different boundary.',
   r'(a) 오른손 법칙: 엄지를 $\mathbf{n}$ 방향으로 두면 나머지 손가락이 $C=\partial S$의 양의 방향으로 감긴다. 머리를 $\mathbf{n}$ 쪽으로 두고 그 방향으로 걸으면 곡면이 왼쪽에 있다. (b) 예제 12.2: 구면 조각과 $z=\sqrt3$의 원판은 유향 경계 $C$를 공유하므로 회전의 유량이 같다. $z=0$의 원판은 경계가 다르다.')],
 (13, 'end_concepts'): [('fig-divergence',
   r'(a) A closed surface with outward normals; the divergence theorem applies to the solid it encloses. (b) An open surface (upper hemisphere) is closed by adding the base disk $D$ with outward normal $-\mathbf{k}$; then $\iint_{S}=\iiint_E\operatorname{div}\mathbf{F}\,dV-\iint_{D}$.',
   r'(a) 바깥 법선을 갖는 닫힌 곡면. 발산 정리는 이 곡면이 둘러싼 입체에 적용된다. (b) 열린 곡면(윗반구면)에는 바깥 법선이 $-\mathbf{k}$인 밑판 $D$를 붙여 닫는다. 그러면 $\iint_{S}=\iiint_E\operatorname{div}\mathbf{F}\,dV-\iint_{D}$이다.')],
}

# ---------------------------------------------------------------------------
# Overrides: (lang, unit, old, new) -- exact, must match once
# ---------------------------------------------------------------------------
OVERRIDES = [
    # --- final answers that are not the last display of a solution
    ('en', 'unit07.tex', r'f(x,y)&=3x+x^2y-y^3+K.', r'f(x,y)&=\boxed{3x+x^2y-y^3+K}.'),
    ('ko', 'unit07.tex', r'f(x,y)&=3x+x^2y-y^3+K.', r'f(x,y)&=\boxed{3x+x^2y-y^3+K}.'),
    ('en', 'unit07.tex', r'Thus $f(x, y, z) = xy^2 + ye^{3z} + K$.', r'Thus $f(x, y, z) = \tboxed{xy^2 + ye^{3z} + K}$.'),
    ('ko', 'unit07.tex', r'따라서 $f(x, y, z) = xy^2 + ye^{3z} + K$.', r'따라서 $f(x, y, z) = \tboxed{xy^2 + ye^{3z} + K}$.'),
    ('en', 'unit09.tex', r'&= z(1+x) \not\equiv 0', r'&= \boxed{z(1+x)} \not\equiv 0'),
    ('ko', 'unit09.tex', r'&= z(1+x) \not\equiv 0', r'&= \boxed{z(1+x)} \not\equiv 0'),
    ('en', 'unit10.tex', r'x+2y-2z+3&=0.', r'&\boxed{x+2y-2z+3=0}.'),
    ('ko', 'unit10.tex', r'x+2y-2z+3&=0.', r'&\boxed{x+2y-2z+3=0}.'),
    ('en', 'unit11.tex', r'$\frac{\pi}{2} + 0 = \frac{\pi}{2}$.', r'$\frac{\pi}{2} + 0 = \tboxed{\dfrac{\pi}{2}}$.'),
    ('ko', 'unit11.tex', r'$\frac{\pi}{2} + 0 = \frac{\pi}{2}$이다.', r'$\frac{\pi}{2} + 0 = \tboxed{\dfrac{\pi}{2}}$이다.'),
    ('en', 'unit14-practice.tex', r'clockwise circulation $-8\pi$.', r'clockwise circulation $\tboxed{-8\pi}$.'),
    ('ko', 'unit14-practice.tex', r'시계 방향의 순환은 $-8\pi$이다.', r'시계 방향의 순환은 $\tboxed{-8\pi}$이다.'),
    ('en', 'unit14-practice.tex', r'outward flux are both $0$.', r'outward flux are both $\tboxed{0}$.'),
    ('ko', 'unit14-practice.tex', r'바깥 유량은 모두 $0$이다.', r'바깥 유량은 모두 $\tboxed{0}$이다.'),
    # --- wording consistency: EN says "outward" in these problem statements
    ('ko', 'unit11.tex', r'경계곡면(양의 방향)일 때', r'경계곡면(양의 방향, 즉 바깥 방향)일 때'),
    ('ko', 'unit13.tex', r'입체 $E$의 경계곡면일 때, $\iint_S', r'입체 $E$의 경계곡면(바깥 방향)일 때, $\iint_S'),
]

# ---------------------------------------------------------------------------
GREEK = {r'\phi': 'φ', r'\theta': 'θ', r'\rho': 'ρ', r'\pi': 'π'}

def pdfplain(s):
    def rep(m):
        t = m.group(1)
        for k, v in GREEK.items():
            t = t.replace(k, v)
        t = re.sub(r'\\[a-zA-Z]+', '', t)
        return t.replace('{', '').replace('}', '')
    return re.sub(r'\$([^$]*)\$', rep, s)

def title_tex(s):
    """Title for headings/TOC with math protected for PDF bookmarks."""
    return re.sub(r'\$([^$]*)\$',
                  lambda m: r'\texorpdfstring{$%s$}{%s}' % (m.group(1), pdfplain('$'+m.group(1)+'$')),
                  inline(s))

def inline(s):
    s = s.replace('　', r'\enspace ')
    s = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', s)
    return s

def eng_sub(s):
    """Typeset a trailing '(English Name)' in a Korean heading more lightly."""
    return re.sub(r'\s*\(([A-Z][^()]*?)\)\s*$', r' {\\mdseries\\color{navy!65}(\1)}', s)

def concept_key(text, lang):
    t = re.sub(r'\$[^$]*\$', '', text)
    if lang == 'en':
        return re.sub(r'\s*\(.*\)\s*$', '', t).strip()
    m = re.search(r'\(([A-Za-z][^()]*)\)', t)
    if not m:
        return None
    return m.group(1).strip()

def split_top_eq(line):
    """Return index of the last top-level '=' (not inside braces, not \\le etc.)."""
    depth = 0; idx = -1; i = 0
    while i < len(line):
        c = line[i]
        if c == '{': depth += 1
        elif c == '}': depth -= 1
        elif c == '=' and depth == 0:
            idx = i
        i += 1
    return idx

def box_final(disp):
    lines = disp.rstrip().split('\n')
    # last non-structural line
    k = len(lines) - 1
    while k >= 0 and (lines[k].strip().startswith(r'\end{') or not lines[k].strip()):
        k -= 1
    line = lines[k].rstrip()
    trail = ''
    if line.endswith('.'):
        line, trail = line[:-1].rstrip(), '.'
    i = split_top_eq(line)
    if i < 0:
        raise ValueError('no = in final line: ' + line)
    lhs, rhs = line[:i+1], line[i+1:].strip()
    lines[k] = lhs + ' ' + r'\boxed{' + rhs + '}' + trail
    return '\n'.join(lines)

# ---------------------------------------------------------------------------
class Out:
    def __init__(self):
        self.buf = []
    def w(self, s=''):
        self.buf.append(s)
    def text(self):
        t = '\n'.join(self.buf)
        t = re.sub(r'\n{3,}', '\n\n', t)
        return t.strip() + '\n'

def fig_env(fname, cap, lang):
    return ('\\begin{figure}[htbp]\n\\centering\n\\begin{adjustbox}{max width=\\linewidth}\n\\input{figures/%s}\n\\end{adjustbox}\n'
            '\\caption{%s}\n\\label{fig:%s:%s}\n\\end{figure}\n') % (fname, cap, lang, fname)

def emit_figs(o, unit, anchor, lang):
    for fname, ce, ck in FIGS.get((unit, anchor), []):
        txt = fig_env(fname, ce if lang == 'en' else ck, lang)
        if anchor.startswith('after_problem'):
            # never 'here': an inline float would be glued between the problem and its solution
            txt = txt.replace('[htbp]', '[tbp]')
        o.w(txt)

def parse_blocks(lines):
    """Group raw lines into blocks: ('h2'|'h3'|'h4', text), ('para', text),
    ('disp', content), ('quote', text), ('table', rows), ('ul', items),
    ('ol', items), ('hr',)."""
    blocks = []; i = 0; n = len(lines)
    while i < n:
        L = lines[i]
        s = L.strip()
        if not s or s == r'\newpage':
            i += 1; continue
        if s.startswith('$$'):
            j = i + 1; buf = []
            while lines[j].strip() != '$$':
                buf.append(lines[j].rstrip()); j += 1
            blocks.append(('disp', '\n'.join(buf))); i = j + 1; continue
        if s == '---':
            blocks.append(('hr',)); i += 1; continue
        m = re.match(r'^(#{1,4}) (.*)$', s)
        if m:
            blocks.append(('h%d' % len(m.group(1)), m.group(2).strip())); i += 1; continue
        if s.startswith('|'):
            rows = []
            while i < n and lines[i].strip().startswith('|'):
                r = lines[i].strip().strip('|').split('|')
                if not re.match(r'^-+$', r[0].strip()):
                    rows.append([c.strip() for c in r])
                i += 1
            blocks.append(('table', rows)); continue
        if s.startswith('> '):
            blocks.append(('quote', s[2:].strip())); i += 1; continue
        if s.startswith('- '):
            items = []
            while i < n and (lines[i].strip().startswith('- ') or not lines[i].strip()):
                if lines[i].strip():
                    items.append(lines[i].strip()[2:])
                i += 1
                # stop list at a blank line followed by non-item
                if i < n and not lines[i].strip() and i + 1 < n and not lines[i+1].strip().startswith('- '):
                    break
            blocks.append(('ul', items)); continue
        if re.match(r'^\d+\. ', s):
            items = []
            while i < n and (re.match(r'^\d+\. ', lines[i].strip()) or not lines[i].strip()):
                if lines[i].strip():
                    items.append(re.sub(r'^\d+\. ', '', lines[i].strip()))
                i += 1
                if i < n and not lines[i].strip() and i + 1 < n and not re.match(r'^\d+\. ', lines[i+1].strip()):
                    break
            blocks.append(('ol', items)); continue
        # paragraph (single line in this source)
        blocks.append(('para', s)); i += 1
    return blocks

def is_heading_para(b):
    return b[0] == 'para' and re.fullmatch(r'\*\*[^*]+\*\*', b[1]) is not None

def disp_tex(content, key=False):
    if key:
        return '\\begin{keyformula}\n$\\displaystyle\n%s\n$\n\\end{keyformula}' % content
    return '\\[\n%s\n\\]' % content

def table_tex(rows, kind):
    if kind == 'method':
        spec = r'>{\RaggedRight\arraybackslash}p{0.25\linewidth}>{\RaggedRight\arraybackslash}p{0.31\linewidth}L'
    else:
        spec = r'>{\RaggedRight\arraybackslash}p{0.36\linewidth}>{\centering\arraybackslash}X'
    out = ['\\begin{center}', '\\small',
           '\\begin{tabularx}{\\linewidth}{%s}' % spec, '\\toprule[0pt]',
           '\\rowcolor{navy}' + ' & '.join('\\thead{%s}' % inline(c) for c in rows[0]) + ' \\\\']
    for k, r in enumerate(rows[1:]):
        pre = '\\rowcolor{softblue}' if k % 2 == 0 else ''
        cells = [inline(c) for c in r]
        if kind != 'method':
            cells = [cells[0]] + ['$\\displaystyle %s$' % c.strip('$') for c in cells[1:]]
        out.append(pre + ' & '.join(cells) + ' \\\\')
    out += ['\\bottomrule', '\\end{tabularx}', '\\end{center}']
    return '\n'.join(out)

# ---------------------------------------------------------------------------
def convert_unit(blocks, lang, unit):
    o = Out()
    h = blocks[0][1]
    m = re.match(r'^(\d+)\. (§[\d.]+) (.*)$', h)
    num, sec, title = m.groups()
    sub = ''
    if lang == 'ko':
        mm = re.match(r'^(.*?)\s*\(([^()]*)\)\s*$', title)
        if mm:
            title, sub = mm.group(1), mm.group(2)
    hdr = title_tex(title) + ' {\\normalfont(%s)}' % sec
    o.w('%% ' + '=' * 70)
    o.w('%% Unit %s  %s  %s' % (num, sec, title))
    o.w('%% ' + '=' * 70)
    o.w('\\unit{%s}{%s}{%s}{%s}{%s\\quad %s}' % (sec, title_tex(title), hdr, sub, sec, title_tex(title)))
    o.w()
    mode = None
    block_type = None   # current concept block type (def/thm/plain)
    block_key = None
    hyp_pending = False; conc_pending = False
    ex = None           # example state
    sol_elems = None
    in_think = False

    def close_block():
        nonlocal block_type
        if block_type == 'def':
            o.w('\\end{defbox}')
        elif block_type == 'thm':
            o.w('\\end{thmbox}')
        block_type = None

    def close_example():
        nonlocal ex, sol_elems
        if ex is None:
            return
        if sol_elems is not None:
            exid = '%d.%d' % (unit, ex)
            # box the final display of the solution
            if exid not in NO_AUTOBOX:
                for k in range(len(sol_elems) - 1, -1, -1):
                    if sol_elems[k][0] == 'disp':
                        sol_elems[k] = ('disp', box_final(sol_elems[k][1]))
                        break
            for kind, val in sol_elems:
                if kind == 'disp':
                    o.w(disp_tex(val))
                else:
                    o.w(val)
                o.w()
        emit_figs(o, unit, 'end_example:%d' % ex, lang)
        ex = None; sol_elems = None

    def close_think():
        nonlocal in_think
        if in_think:
            o.w('\\end{thinkbox}')
            in_think = False

    for b in blocks[1:]:
        kind = b[0]
        if kind == 'hr':
            continue
        if kind == 'h3':
            m3 = re.match(r'^(\d+)\.(\d+) (.*)$', b[1])
            sect = m3.group(3)
            close_example(); close_block(); close_think()
            if mode == 'concepts':
                emit_figs(o, unit, 'end_concepts', lang)
            if sect.startswith('Key Concepts') or sect.startswith('핵심 개념'):
                mode = 'concepts'; o.w('\\section{%s}' % sect)
            elif 'Worked Example' in sect or sect.startswith('대표 예제'):
                mode = 'examples'; o.w('\\Needspace{16\\baselineskip}'); o.w('\\section{%s}' % sect)
            else:
                mode = 'think'
                q = re.split(r' — ', sect, maxsplit=1)
                label, question = q[0], q[1]
                o.w('\\section[%s — %s]{%s}' % (label, title_tex(question), label))
                o.w('\\begin{thinkbox}{%s}' % title_tex(question))
                in_think = True
            o.w()
            continue
        if kind == 'h4':
            close_example()
            m4 = re.match(r'^(Example|예제) (\d+) · (.*)$', b[1])
            ex = int(m4.group(2))
            # the problem's figure floats (t/b/p); emitting it before the box keeps
            # the problem and the start of its solution together
            emit_figs(o, unit, 'after_problem:%d' % ex, lang)
            o.w('\\begin{example}{%s}' % title_tex(m4.group(3)))
            continue
        if kind == 'quote':
            txt = b[1]
            txt = re.sub(r'^\*\*(Caution\.|주의)\*\*\s*', '', txt)
            if ex is not None:
                close_example()
            close_block(); close_think()
            o.w('\\begin{caution}\n%s\n\\end{caution}' % inline(txt)); o.w()
            continue
        # ---------------- examples
        if ex is not None:
            if kind == 'para' and b[1] in ('**Solution**', '**풀이**'):
                o.w('\\end{example}')
                o.w('\\solution'); o.w()
                sol_elems = []
                continue
            if sol_elems is None:
                if kind == 'para':
                    o.w(inline(b[1]))
                elif kind == 'disp':
                    o.w(disp_tex(b[1]))
                o.w()
                continue
            if kind == 'para':
                t = b[1]
                mpart = re.match(r'^\*\*(.+?)\*\*\s*(.*)$', t)
                if mpart and not t.endswith('**'):
                    t = '\\solpart{%s}%s' % (mpart.group(1), inline(mpart.group(2)))
                else:
                    t = inline(t)
                sol_elems.append(('para', t))
            elif kind == 'disp':
                sol_elems.append(('disp', b[1]))
            continue
        # ---------------- concepts
        if mode == 'concepts':
            if is_heading_para(b):
                text = b[1][2:-2]
                key = concept_key(text, lang)
                typ = CONCEPT_TYPE.get(key, 'plain')
                if typ == 'sub':
                    o.w('\\subconcepthead{%s}' % inline(text)); continue
                close_block()
                emit_figs(o, unit, 'before:%s' % key, lang)
                block_type, block_key = typ, key
                shown = eng_sub(inline(text)) if lang == 'ko' else inline(text)
                if typ == 'def':
                    o.w('\\begin{defbox}{%s}' % shown)
                elif typ == 'thm':
                    o.w('\\begin{thmbox}{%s}' % shown)
                    hyp_pending = key in HYP_CONC; conc_pending = key in HYP_CONC
                else:
                    o.w('\\concepthead{%s}' % shown)
                continue
            if kind == 'para':
                t = inline(b[1])
                if block_type == 'thm' and hyp_pending:
                    t = '\\hyp ' + t; hyp_pending = False
                o.w(t); o.w(); continue
            if kind == 'disp':
                c = b[1]
                single = '\\begin{aligned}' not in c
                key = False
                if block_type in ('def', 'plain', None):
                    if single and not c.rstrip().endswith('.'):
                        key = True
                    if any(f in c for f in FORCE_KEY):
                        key = True
                    if any(f in c for f in NEVER_KEY):
                        key = False
                if block_type == 'thm' and conc_pending:
                    o.w('\\conc'); conc_pending = False
                o.w(disp_tex(c, key)); o.w(); continue
            if kind == 'ul':
                o.w('\\begin{itemize}')
                for it in b[1]:
                    o.w('\\item ' + inline(it))
                o.w('\\end{itemize}'); o.w(); continue
            if kind == 'table':
                o.w(table_tex(b[1], 'thm')); o.w(); continue
        # ---------------- think further
        if mode == 'think':
            if kind == 'para':
                o.w(inline(b[1])); o.w()
            elif kind == 'disp':
                o.w(disp_tex(b[1])); o.w()
            continue
        raise ValueError('unhandled block %r in unit %s mode %s' % (b, unit, mode))
    close_example(); close_block(); close_think()
    if mode == 'concepts':
        emit_figs(o, unit, 'end_concepts', lang)
    return o.text()

def convert_front(blocks, lang):
    """'Choosing a Method' page."""
    o = Out()
    title = blocks[0][1]
    o.w('%% Choosing a Method')
    hdr = title
    o.w('\\unnumberedunit{%s}{%s}{%s}{%s}' % ('Start here' if lang == 'en' else '시작하기', title, hdr, title))
    o.w()
    for b in blocks[1:]:
        if b[0] == 'para':
            o.w(inline(b[1])); o.w()
        elif b[0] == 'table':
            o.w(table_tex(b[1], 'method')); o.w()
        else:
            raise ValueError(b)
    return o.text()

def convert_practice(blocks, lang):
    o = Out()
    h = blocks[0][1]
    m = re.match(r'^(\d+)\. (.*)$', h)
    title = m.group(2)
    o.w('%% Practice problems')
    o.w('\\unit{%s}{%s}{%s}{}{%s}' % ('Self-check' if lang == 'en' else '자가 점검', title, title, title))
    o.w()
    sol_n = None; elems = []
    def flush():
        nonlocal elems, sol_n
        if sol_n is None:
            return
        pid = 'P%d' % sol_n
        if pid not in NO_AUTOBOX:
            for k in range(len(elems) - 1, -1, -1):
                if elems[k][0] == 'disp':
                    elems[k] = ('disp', box_final(elems[k][1])); break
        for kind, v in elems:
            o.w(disp_tex(v) if kind == 'disp' else v); o.w()
        elems = []
    for b in blocks[1:]:
        if b[0] == 'para' and sol_n is None:
            o.w(inline(b[1])); o.w()
        elif b[0] == 'ol':
            o.w('\\begin{problemlist}')
            for it in b[1]:
                o.w('\\item ' + inline(it))
            o.w('\\end{problemlist}'); o.w()
        elif b[0] == 'h3':
            o.w('\\clearpage')
            o.w('\\section{%s}' % b[1]); o.w()
        elif b[0] == 'h4':
            flush()
            mm = re.match(r'^(\d+)\. (.*)$', b[1])
            sol_n = int(mm.group(1))
            o.w('\\practicesol{%d}{%s}' % (sol_n, title_tex(mm.group(2))))
        elif b[0] == 'para':
            elems.append(('para', inline(b[1])))
        elif b[0] == 'disp':
            elems.append(('disp', b[1]))
        else:
            raise ValueError(b)
    flush()
    return o.text()

def main():
    lines = SRC.read_text(encoding='utf-8').split('\n')
    cut = lines.index('\\newpage')
    parts = {'en': lines[:cut], 'ko': lines[cut+1:]}
    for lang, pl in parts.items():
        blocks = parse_blocks(pl)
        # split by h2
        chunks = []; cur = None
        for b in blocks:
            if b[0] == 'h2':
                cur = [b]; chunks.append(cur)
            elif cur is not None:
                cur.append(b)
        outdir = ROOT / lang
        outdir.mkdir(exist_ok=True)
        files = {}
        for ch in chunks:
            h = ch[0][1]
            if h in ('Contents', '목차'):
                continue
            if h in ('Choosing a Method', '풀이 방법 고르기'):
                files['front-method.tex'] = convert_front(ch, lang); continue
            m = re.match(r'^(\d+)\. ', h)
            n = int(m.group(1))
            if n == 14:
                files['unit14-practice.tex'] = convert_practice(ch, lang)
            else:
                files['unit%02d.tex' % n] = convert_unit(ch, lang, n)
        for (lg, fn, old, new) in OVERRIDES:
            if lg != lang:
                continue
            c = files[fn].count(old)
            if c != 1:
                sys.exit('override not unique (%d) in %s/%s: %r' % (c, lang, fn, old[:60]))
            files[fn] = files[fn].replace(old, new)
        for fn, txt in files.items():
            # a display continues the paragraph that introduces it (no empty paragraph before \[)
            txt = re.sub(r'([^\n}])\n\n(\\\[)', r'\1\n\2', txt)
            # ASCII apostrophe: typeset as a curly quote by the Latin font (avoids CJK spacing)
            txt = txt.replace('\u2019', "'")
            (outdir / fn).write_text(txt, encoding='utf-8')
        print(lang, sorted(files))

if __name__ == '__main__':
    main()
