# Prescriptions: which formulas the lenses use

A prescription is the list of numbers that defines a lens: the shape of each surface, the distances and the
glasses. This page is about the shapes. It says which formulas the lenses in LensAtlas use, how often, how that
changed over time, and what to watch for when a package reads them.

The tables and charts are made by `python tools/update_prescriptions.py`. Run it again after lenses were added.
[catalog/prescriptions.csv](catalog/prescriptions.csv) has the same data for each lens, for example to find all lenses
with a certain power.

## The formulas

Every formula gives the height z of the surface above a flat plane, at the distance r from the axis. R is the radius
of curvature and c = 1/R.

| form | formula | in lens.md |
|---|---|---|
| sphere | z = c r² / (1 + √(1 − c² r²)) | `radius` |
| conic | z = c r² / (1 + √(1 − (1+K) c² r²)) | `K` |
| even asphere | conic + A4 r⁴ + A6 r⁶ + A8 r⁸ + … | `A4`, `A6` … |
| odd asphere | conic + A3 r³ + A4 r⁴ + A5 r⁵ + … | `A3`, `A4` … |
| Forbes Qcon | conic + u⁴ (Q0 + Q1 (6u² − 5) + Q2 (28u⁴ − 42u² + 15) + …), u = r / r_norm | `r_norm`, `Q0`, `Q1` … |
| Forbes Qbfs | sphere + u² (1 − u²) / √(1 − c² r²) × (Qbfs0 + Qbfs1 (13 − 16u²) / √19 + …), u = r / r_norm | `r_norm`, `Qbfs0`, `Qbfs1` … |
| XY polynomial | conic + sum of C xᵐ yⁿ, with r² = x² + y² | `x^2 y^1` … |
| Zernike | conic + sum of C Z(r / r_norm, angle) | `Z5` …, `r_norm`, `order` |
| gradient index | the shape is one of the others, and in the glass n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ | `gradient`, `N0`, `N1` … |
| toroid | a curve y(z) turned around an axis beside it, so two radii | `radius` with two numbers |
| biconic | (x²/Rx + y²/Ry) / (1 + sqrt(1 − (1+Kx)(x/Rx)² − (1+Ky)(y/Ry)²)), plus XY terms | `radius` with two values, `K`, `x^2 y^1` … |
| anamorphic asphere | two radii and two conic constants in one root, plus AR ((1−AP) x² + (1+AP) y²)² + … | `radius` with two numbers, `Kx`, `Ky`, `AR`, `AP` … |
| off-axis conic | a conic seen from a point beside its axis, plus XY terms | `a`, `b`, `t (deg)`, `x^2 y^1` … |
| superconic | A z² − 2 B z + C = 0, with A, B and C from powers of x² + y² + z² | `k`, `U1`, `V1`, `U2` … |
| cubic spline | piecewise third powers of r through given points | `rho(i)`, `sag(i)`, `M(i)` |

- **K is 0 for a sphere, −1 for a parabola.** LensAtlas always writes it this way, whatever the patent does.
- r is a distance, so it is never negative. This matters for the odd powers.
- Toroid, off-axis conic, superconic and spline occur in a few lenses only. Their Conventions have the full formula.
- Coefficients have the unit that makes z come out in mm.
- If one lens needs another formula or another sign, its section Conventions says so. That section always wins.

## How often each form occurs

<!-- forms -->

| form | lenses | share | sources | published |
|---|---:|---:|---:|---:|
| Spheres and planes, nothing else | 9,344 | 28% | 2,880 | 1894 to 2026 |
| Conic constant, on any surface | 15,409 | 47% | 3,877 | 1974 to 2026 |
| Even powers of r | 21,618 | 66% | 5,143 | 1975 to 2026 |
| Odd powers of r | 1,468 | 4% | 402 | 1983 to 2026 |
| Forbes Qcon | 26 | under 1% | 5 | 2023 to 2026 |
| Forbes Qbfs | 1 | under 1% | 1 | 2024 |
| XY polynomial | 727 | 2% | 175 | 1983 to 2026 |
| Zernike polynomials | 15 | under 1% | 6 | 2002 to 2024 |
| Biconic, two radii in one square root | 27 | under 1% | 11 | 1999 to 2026 |
| Off-axis conic, with its origin at the used part | 32 | under 1% | 9 | 2000 to 2005 |
| Toroid whose cross curve changes and twists along the main curve | 5 | under 1% | 1 | 2005 |
| Cubic spline, given point by point | 3 | under 1% | 3 | 1976 to 2003 |
| Superconic | 1 | under 1% | 1 | 2014 |
| Anamorphic asphere, two radii and aspheric terms | 115 | under 1% | 23 | 1983 to 2024 |
| Cylinder or toroid | 526 | 2% | 98 | 1977 to 2024 |
| Diffractive surface | 388 | 1% | 83 | 1993 to 2021 |
| Grating | 13 | under 1% | 10 | 2023 |
| Gradient index | 706 | 2% | 75 | 1978 to 2003 |
| Ideal lens (stands for unknown optics) | 22 | under 1% | 13 | 1936 to 2004 |

A lens counts in every form it has, so the shares add up to more than 100%. 30,376 of 32,844 lenses need nothing but spheres, conics, even powers and odd powers.

<!-- end of forms -->

## How the forms changed over time

Only patents, by the year they were published. A lens is in one column only, that of its most unusual form. "Other" are
cylinders, toroids, splines, superconics, diffractive surfaces, gradient index and ideal lenses. Freeform means XY
polynomials, Zernike terms and off-axis conics.

<!-- kinds -->

![Share of each kind by period](catalog/prescriptions-kinds.svg)

| published | spheres only | conic only | even asphere | odd asphere | other | Forbes Q | freeform | lenses |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| before 1970 | 226 | 0 | 0 | 0 | 1 | 0 | 0 | 227 |
| 1970 to 1979 | 678 | 19 | 83 | 0 | 5 | 0 | 0 | 785 |
| 1980 to 1989 | 2,356 | 29 | 757 | 77 | 364 | 0 | 12 | 3,595 |
| 1990 to 1994 | 1,198 | 56 | 1,262 | 23 | 392 | 0 | 1 | 2,932 |
| 1995 to 1999 | 1,528 | 75 | 1,876 | 27 | 441 | 0 | 41 | 3,988 |
| 2000 to 2004 | 863 | 7 | 1,767 | 18 | 322 | 0 | 342 | 3,319 |
| 2005 to 2009 | 452 | 19 | 1,621 | 87 | 117 | 0 | 127 | 2,423 |
| 2010 to 2014 | 532 | 5 | 2,926 | 182 | 9 | 0 | 10 | 3,664 |
| 2015 to 2019 | 723 | 8 | 4,185 | 659 | 21 | 0 | 59 | 5,655 |
| 2020 to 2024 | 523 | 4 | 3,524 | 249 | 15 | 3 | 114 | 4,432 |
| since 2025 | 254 | 0 | 1,336 | 143 | 0 | 24 | 35 | 1,792 |

<!-- end of kinds -->

## How the highest power changed over time

Lenses with at least one aspheric term. For freeform surfaces the power is the sum of both, so x² y⁴ counts as 6. Qcon
terms count as the power they contain. "Middle lens" is the median: half of the lenses are at or below it.

<!-- orders -->

![Highest power by period](catalog/prescriptions-orders.svg)

| published | up to r<sup>8</sup> | r<sup>10</sup> | r<sup>12</sup>, r<sup>14</sup> | r<sup>16</sup> | r<sup>18</sup>, r<sup>20</sup> | above r<sup>20</sup> | middle lens | highest | aspheric surfaces, middle lens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1970 to 1979 | 39 | 33 | 9 | 0 | 2 | 0 | r<sup>10</sup> | r<sup>20</sup> | 1 |
| 1980 to 1989 | 241 | 515 | 92 | 21 | 4 | 0 | r<sup>10</sup> | r<sup>20</sup> | 2 |
| 1990 to 1994 | 548 | 589 | 187 | 23 | 3 | 2 | r<sup>10</sup> | r<sup>40</sup> | 2 |
| 1995 to 1999 | 629 | 1,254 | 250 | 41 | 13 | 0 | r<sup>10</sup> | r<sup>20</sup> | 2 |
| 2000 to 2004 | 911 | 960 | 397 | 44 | 19 | 2 | r<sup>10</sup> | r<sup>26</sup> | 3 |
| 2005 to 2009 | 410 | 1,009 | 358 | 97 | 53 | 0 | r<sup>10</sup> | r<sup>20</sup> | 4 |
| 2010 to 2014 | 402 | 1,258 | 846 | 557 | 61 | 2 | r<sup>10</sup> | r<sup>40</sup> | 6 |
| 2015 to 2019 | 596 | 1,008 | 1,160 | 1,795 | 364 | 0 | r<sup>14</sup> | r<sup>20</sup> | 8 |
| 2020 to 2024 | 218 | 449 | 401 | 1,213 | 1,512 | 111 | r<sup>16</sup> | r<sup>30</sup> | 12 |
| since 2025 | 68 | 242 | 304 | 201 | 385 | 338 | r<sup>16</sup> | r<sup>30</sup> | 8 |

<!-- end of orders -->

Part of this growth comes from the mix, because more and more of the patents are about phone lenses. So here is the
highest power of the middle lens for each kind of lens. Cells with fewer than 10 lenses are empty.

<!-- uses -->

| middle lens | 1970 to 1979 | 1980 to 1989 | 1990 to 1994 | 1995 to 1999 | 2000 to 2004 | 2005 to 2009 | 2010 to 2014 | 2015 to 2019 | 2020 to 2024 | since 2025 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| miniature camera lens |  |  |  |  | r<sup>10</sup> | r<sup>12</sup> | r<sup>16</sup> | r<sup>16</sup> | r<sup>20</sup> | r<sup>22</sup> |
| zoom lens |  | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>12</sup> |
| wide-angle and fisheye |  |  |  | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>14</sup> | r<sup>20</sup> | r<sup>20</sup> |
| camera lens, normal field | r<sup>6</sup> | r<sup>10</sup> | r<sup>8</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>14</sup> | r<sup>14</sup> |

<!-- end of uses -->

## Who uses what

Owners with at least 100 aspheric lenses. Companies that merged or changed their name are counted together.

<!-- owners -->

| owner | aspheric lenses | middle lens | above r<sup>20</sup> | odd powers | use a conic constant |
|---|---:|---:|---:|---:|---:|
| Olympus | 3,385 | r<sup>10</sup> | 0 | 2 | 43% |
| Largan | 3,370 | r<sup>16</sup> | 332 | 5 | 99% |
| Canon | 3,125 | r<sup>10</sup> | 0 | 245 | 58% |
| Fujifilm and Fujinon | 1,703 | r<sup>12</sup> | 2 | 1,048 | 65% |
| AAC and Raytech | 1,514 | r<sup>18</sup> | 39 | 0 | 100% |
| Konica Minolta | 1,429 | r<sup>12</sup> | 1 | 28 | 46% |
| Nikon | 1,309 | r<sup>10</sup> | 0 | 26 | 65% |
| Panasonic | 642 | r<sup>12</sup> | 0 | 0 | 53% |
| Ricoh | 507 | r<sup>10</sup> | 0 | 1 | 62% |
| Samsung | 404 | r<sup>12</sup> | 50 | 0 | 89% |
| Kantatsu | 351 | r<sup>16</sup> | 0 | 0 | 95% |
| Hoya and Pentax | 346 | r<sup>8</sup> | 0 | 12 | 41% |
| Sony | 329 | r<sup>10</sup> | 0 | 21 | 45% |
| Sunny | 291 | r<sup>20</sup> | 5 | 0 | 96% |
| Zeiss | 216 | r<sup>10</sup> | 5 | 0 | 56% |
| others | 3,325 | r<sup>10</sup> | 21 | 80 | 73% |

<!-- end of owners -->

## Lenses for testing a package

Forms that are rare here. They are the best tests for a package that says it supports them.

<!-- rare -->

| form | where |
|---|---|
| Forbes Qcon | [US11635596B2](designs/US/11635/US11635596B2/source.md) (2 lenses), [US12306384B2](designs/US/12306/US12306384B2/source.md) (5 lenses), [US12332453B2](designs/US/12332/US12332453B2/source.md), [US12498545B2](designs/US/12498/US12498545B2/source.md) (5 lenses), [US12593119B2](designs/US/12593/US12593119B2/source.md) (13 lenses) |
| Forbes Qbfs | [US11934105B2](designs/US/11934/US11934105B2/source.md) |
| XY polynomial | [US4383740A](designs/US/4383/US4383740A/source.md) (3 lenses), [US4457592A](designs/US/4457/US4457592A/source.md) (2 lenses), [US4497540A](designs/US/4497/US4497540A/source.md) (2 lenses), [US4650292A](designs/US/4650/US4650292A/source.md) (5 lenses), [US5274406A](designs/US/5274/US5274406A/source.md), [US5515122A](designs/US/5515/US5515122A/source.md) (2 lenses), [US5706136A](designs/US/5706/US5706136A/source.md) (5 lenses), [US5886824A](designs/US/5886/US5886824A/source.md), [US5912764A](designs/US/5912/US5912764A/source.md) (5 lenses), [US5917656A](designs/US/5917/US5917656A/source.md) (5 lenses), [US5917662A](designs/US/5917/US5917662A/source.md), [US5936773A](designs/US/5936/US5936773A/source.md) (2 lenses), [US5963376A](designs/US/5963/US5963376A/source.md) (7 lenses), [US5973858A](designs/US/5973/US5973858A/source.md) (6 lenses), [US6008948A](designs/US/6008/US6008948A/source.md) (6 lenses), [US6028709A](designs/US/6028/US6028709A/source.md) (6 lenses), [US6034823A](designs/US/6034/US6034823A/source.md) (4 lenses), [US6078411A](designs/US/6078/US6078411A/source.md) (5 lenses), [US6084715A](designs/US/6084/US6084715A/source.md), [US6094315A](designs/US/6094/US6094315A/source.md) (4 lenses), [US6097542A](designs/US/6097/US6097542A/source.md) (7 lenses), [US6097550A](designs/US/6097/US6097550A/source.md) (4 lenses), [US6104537A](designs/US/6104/US6104537A/source.md) (7 lenses), [US6104539A](designs/US/6104/US6104539A/source.md) (3 lenses), [US6120156A](designs/US/6120/US6120156A/source.md) (2 lenses), [US6124977A](designs/US/6124/US6124977A/source.md) (3 lenses), [US6124986A](designs/US/6124/US6124986A/source.md) (2 lenses), [US6124989A](designs/US/6124/US6124989A/source.md) (3 lenses), [US6134051A](designs/US/6134/US6134051A/source.md) (6 lenses), [US6147808A](designs/US/6147/US6147808A/source.md) (8 lenses), [US6163400A](designs/US/6163/US6163400A/source.md) (2 lenses), [US6166843A](designs/US/6166/US6166843A/source.md) (3 lenses), [US6166858A](designs/US/6166/US6166858A/source.md) (5 lenses), [US6166859A](designs/US/6166/US6166859A/source.md) (2 lenses), [US6178048B1](designs/US/6178/US6178048B1/source.md), [US6178052B1](designs/US/6178/US6178052B1/source.md) (5 lenses), [US6185046B1](designs/US/6185/US6185046B1/source.md) (2 lenses), [US6201646B1](designs/US/6201/US6201646B1/source.md) (3 lenses), [US6201648B1](designs/US/6201/US6201648B1/source.md) (8 lenses), [US6204978B1](designs/US/6204/US6204978B1/source.md) (6 lenses), [US6208468B1](designs/US/6208/US6208468B1/source.md) (2 lenses), [US6249391B1](designs/US/6249/US6249391B1/source.md) (14 lenses), [US6252728B1](designs/US/6252/US6252728B1/source.md) (7 lenses), [US6259564B1](designs/US/6259/US6259564B1/source.md) (3 lenses), [US6268963B1](designs/US/6268/US6268963B1/source.md) (3 lenses), [US6270224B1](designs/US/6270/US6270224B1/source.md) (3 lenses), [US6278553B1](designs/US/6278/US6278553B1/source.md) (2 lenses), [US6282008B1](designs/US/6282/US6282008B1/source.md) (2 lenses), [US6310728B1](designs/US/6310/US6310728B1/source.md) (2 lenses), [US6313942B1](designs/US/6313/US6313942B1/source.md) (6 lenses), [US6327094B1](designs/US/6327/US6327094B1/source.md) (10 lenses), [US6337776B1](designs/US/6337/US6337776B1/source.md) (3 lenses), [US6366411B1](designs/US/6366/US6366411B1/source.md) (10 lenses), [US6388792B1](designs/US/6388/US6388792B1/source.md), [US6396639B1](designs/US/6396/US6396639B1/source.md) (2 lenses), [US6426841B1](designs/US/6426/US6426841B1/source.md) (3 lenses), [US6448998B1](designs/US/6448/US6448998B1/source.md) (2 lenses), [US6462881B2](designs/US/6462/US6462881B2/source.md) (2 lenses), [US6464363B1](designs/US/6464/US6464363B1/source.md) (5 lenses), [US6466383B1](designs/US/6466/US6466383B1/source.md) (5 lenses), [US6473249B1](designs/US/6473/US6473249B1/source.md) (5 lenses), [US6501602B2](designs/US/6501/US6501602B2/source.md) (6 lenses), [US6510006B1](designs/US/6510/US6510006B1/source.md) (13 lenses), [US6522475B2](designs/US/6522/US6522475B2/source.md) (6 lenses), [US6529330B1](designs/US/6529/US6529330B1/source.md) (4 lenses), [US6545810B1](designs/US/6545/US6545810B1/source.md) (8 lenses), [US6549332B2](designs/US/6549/US6549332B2/source.md) (5 lenses), [US6603608B2](designs/US/6603/US6603608B2/source.md) (28 lenses), [US6626541B2](designs/US/6626/US6626541B2/source.md) (2 lenses), [US6636360B1](designs/US/6636/US6636360B1/source.md) (3 lenses), [US6639729B2](designs/US/6639/US6639729B2/source.md) (4 lenses), [US6643062B1](designs/US/6643/US6643062B1/source.md) (4 lenses), [US6646812B2](designs/US/6646/US6646812B2/source.md) (2 lenses), [US6671099B2](designs/US/6671/US6671099B2/source.md) (8 lenses), [US6690517B2](designs/US/6690/US6690517B2/source.md) (6 lenses), [US6758570B2](designs/US/6758/US6758570B2/source.md) (2 lenses), [US6760164B2](designs/US/6760/US6760164B2/source.md) (5 lenses), [US6775073B2](designs/US/6775/US6775073B2/source.md) (4 lenses), [US6788343B1](designs/US/6788/US6788343B1/source.md) (15 lenses), [US6795223B2](designs/US/6795/US6795223B2/source.md) (6 lenses), [US6798583B1](designs/US/6798/US6798583B1/source.md) (3 lenses), [US6801375B2](designs/US/6801/US6801375B2/source.md) (4 lenses), [US6833965B2](designs/US/6833/US6833965B2/source.md) (5 lenses), [US6842280B2](designs/US/6842/US6842280B2/source.md) (6 lenses), [US6850370B2](designs/US/6850/US6850370B2/source.md) (8 lenses), [US6853470B2](designs/US/6853/US6853470B2/source.md), [US6876390B1](designs/US/6876/US6876390B1/source.md) (2 lenses), [US6894263B2](designs/US/6894/US6894263B2/source.md) (10 lenses), [US6900951B2](designs/US/6900/US6900951B2/source.md) (4 lenses), [US6926409B2](designs/US/6926/US6926409B2/source.md) (3 lenses), [US6950245B2](designs/US/6950/US6950245B2/source.md) (15 lenses), [US6951395B2](designs/US/6951/US6951395B2/source.md), [US6961187B2](designs/US/6961/US6961187B2/source.md), [US6984044B2](designs/US/6984/US6984044B2/source.md) (4 lenses), [US6991338B2](designs/US/6991/US6991338B2/source.md) (3 lenses), [US7001031B2](designs/US/7001/US7001031B2/source.md) (3 lenses), [US7012756B2](designs/US/7012/US7012756B2/source.md) (3 lenses), [US7016124B2](designs/US/7016/US7016124B2/source.md) (4 lenses), [US7019909B2](designs/US/7019/US7019909B2/source.md) (10 lenses), [US7021770B2](designs/US/7021/US7021770B2/source.md) (10 lenses), [US7025468B2](designs/US/7025/US7025468B2/source.md) (5 lenses), [US7086742B2](designs/US/7086/US7086742B2/source.md) (4 lenses), [US7101052B2](designs/US/7101/US7101052B2/source.md) (3 lenses), [US7106527B2](designs/US/7106/US7106527B2/source.md), [US7110191B2](designs/US/7110/US7110191B2/source.md), [US7113349B2](designs/US/7113/US7113349B2/source.md) (4 lenses), [US7114818B2](designs/US/7114/US7114818B2/source.md) (10 lenses), [US7133217B2](designs/US/7133/US7133217B2/source.md) (3 lenses), [US7446946B2](designs/US/7446/US7446946B2/source.md), [US7920331B2](designs/US/7920/US7920331B2/source.md) (6 lenses), [US8194230B2](designs/US/8194/US8194230B2/source.md) (2 lenses), [US8279404B2](designs/US/8279/US8279404B2/source.md), [US8810903B2](designs/US/8810/US8810903B2/source.md), [US9182578B2](designs/US/9182/US9182578B2/source.md) (9 lenses), [US9229206B2](designs/US/9229/US9229206B2/source.md) (4 lenses), [US9239453B2](designs/US/9239/US9239453B2/source.md) (2 lenses), [US9239521B2](designs/US/9239/US9239521B2/source.md), [US9268122B2](designs/US/9268/US9268122B2/source.md), [US9268123B2](designs/US/9268/US9268123B2/source.md) (2 lenses), [US9298100B2](designs/US/9298/US9298100B2/source.md) (7 lenses), [US9304408B2](designs/US/9304/US9304408B2/source.md) (4 lenses), [US9442386B2](designs/US/9442/US9442386B2/source.md) (2 lenses), [US9459539B2](designs/US/9459/US9459539B2/source.md) (2 lenses), [US9482961B2](designs/US/9482/US9482961B2/source.md) (3 lenses), [US9541841B2](designs/US/9541/US9541841B2/source.md) (5 lenses), [US9703084B2](designs/US/9703/US9703084B2/source.md), [US9933710B2](designs/US/9933/US9933710B2/source.md), [US10007187B2](designs/US/10007/US10007187B2/source.md) (3 lenses), [US10048482B2](designs/US/10048/US10048482B2/source.md), [US10139734B2](designs/US/10139/US10139734B2/source.md) (2 lenses), [US10175486B2](designs/US/10175/US10175486B2/source.md), [US10254653B2](designs/US/10254/US10254653B2/source.md) (2 lenses), [US10302926B2](designs/US/10302/US10302926B2/source.md) (2 lenses), [US10481500B2](designs/US/10481/US10481500B2/source.md) (3 lenses), [US10527832B2](designs/US/10527/US10527832B2/source.md) (2 lenses), [US10606048B2](designs/US/10606/US10606048B2/source.md), [US10877359B2](designs/US/10877/US10877359B2/source.md), [double_amici_spect](designs/collections/LensLibrary/double_amici_spect/lens.md), [US10928720B2](designs/US/10928/US10928720B2/source.md) (6 lenses), [US11137688B2](designs/US/11137/US11137688B2/source.md) (2 lenses), [US11187968B2](designs/US/11187/US11187968B2/source.md) (3 lenses), [US11650510B2](designs/US/11650/US11650510B2/source.md) (6 lenses), [US11662554B2](designs/US/11662/US11662554B2/source.md) (4 lenses), [US11693210B2](designs/US/11693/US11693210B2/source.md) (4 lenses), [US11698511B2](designs/US/11698/US11698511B2/source.md) (4 lenses), [US11733482B2](designs/US/11733/US11733482B2/source.md) (5 lenses), [US11747591B2](designs/US/11747/US11747591B2/source.md) (4 lenses), [US11747592B2](designs/US/11747/US11747592B2/source.md) (4 lenses), [US11788958B2](designs/US/11788/US11788958B2/source.md) (4 lenses), [US11803031B2](designs/US/11803/US11803031B2/source.md) (4 lenses), [US11835685B2](designs/US/11835/US11835685B2/source.md) (4 lenses), [US11835791B2](designs/US/11835/US11835791B2/source.md) (3 lenses), [US11846772B2](designs/US/11846/US11846772B2/source.md) (2 lenses), [US11886041B2](designs/US/11886/US11886041B2/source.md) (6 lenses), [US11914223B2](designs/US/11914/US11914223B2/source.md), [US11933949B2](designs/US/11933/US11933949B2/source.md) (6 lenses), [US11940623B2](designs/US/11940/US11940623B2/source.md) (5 lenses), [US11947188B2](designs/US/11947/US11947188B2/source.md) (5 lenses), [US11966017B2](designs/US/11966/US11966017B2/source.md) (6 lenses), [US12001080B2](designs/US/12001/US12001080B2/source.md) (4 lenses), [US12001081B2](designs/US/12001/US12001081B2/source.md) (3 lenses), [US12055790B2](designs/US/12055/US12055790B2/source.md) (4 lenses), [US12105257B2](designs/US/12105/US12105257B2/source.md) (3 lenses), [US12130411B2](designs/US/12130/US12130411B2/source.md) (4 lenses), [US12181647B2](designs/US/12181/US12181647B2/source.md) (3 lenses), [US12259556B2](designs/US/12259/US12259556B2/source.md), [US12270976B2](designs/US/12270/US12270976B2/source.md) (4 lenses), [US12321040B2](designs/US/12321/US12321040B2/source.md) (6 lenses), [US12339520B2](designs/US/12339/US12339520B2/source.md) (4 lenses), [US12366727B2](designs/US/12366/US12366727B2/source.md), [US12411315B2](designs/US/12411/US12411315B2/source.md) (3 lenses), [US12504680B2](designs/US/12504/US12504680B2/source.md) (4 lenses), [US12554188B2](designs/US/12554/US12554188B2/source.md) (4 lenses), [US12663626B2](designs/US/12663/US12663626B2/source.md) (5 lenses), [US12669755B2](designs/US/12669/US12669755B2/source.md) (3 lenses) |
| Zernike polynomials | [US6452727B1](designs/US/6452/US6452727B1/source.md) (4 lenses), [US6646811B2](designs/US/6646/US6646811B2/source.md), [US7145706B2](designs/US/7145/US7145706B2/source.md) (2 lenses), [US10139734B2](designs/US/10139/US10139734B2/source.md), [US11933949B2](designs/US/11933/US11933949B2/source.md) (6 lenses), [US11934105B2](designs/US/11934/US11934105B2/source.md) |
| Biconic, two radii in one square root | [US5905597A](designs/US/5905/US5905597A/source.md), [US9304408B2](designs/US/9304/US9304408B2/source.md) (3 lenses), [US9541841B2](designs/US/9541/US9541841B2/source.md), [US10139734B2](designs/US/10139/US10139734B2/source.md) (2 lenses), [US10254653B2](designs/US/10254/US10254653B2/source.md) (2 lenses), [US10527832B2](designs/US/10527/US10527832B2/source.md) (2 lenses), [US10606048B2](designs/US/10606/US10606048B2/source.md), [US11137688B2](designs/US/11137/US11137688B2/source.md) (2 lenses), [US11650510B2](designs/US/11650/US11650510B2/source.md) (6 lenses), [US11788958B2](designs/US/11788/US11788958B2/source.md) (4 lenses), [US12669755B2](designs/US/12669/US12669755B2/source.md) (3 lenses) |
| Off-axis conic, with its origin at the used part | [US6166859A](designs/US/6166/US6166859A/source.md) (2 lenses), [US6204978B1](designs/US/6204/US6204978B1/source.md) (3 lenses), [US6268963B1](designs/US/6268/US6268963B1/source.md) (3 lenses), [US6366411B1](designs/US/6366/US6366411B1/source.md) (10 lenses), [US6426841B1](designs/US/6426/US6426841B1/source.md) (2 lenses), [US6522475B2](designs/US/6522/US6522475B2/source.md) (3 lenses), [US6636360B1](designs/US/6636/US6636360B1/source.md) (2 lenses), [US6639729B2](designs/US/6639/US6639729B2/source.md) (2 lenses), [US6842280B2](designs/US/6842/US6842280B2/source.md) (5 lenses) |
| Toroid whose cross curve changes and twists along the main curve | [US6929373B2](designs/US/6929/US6929373B2/source.md) (5 lenses) |
| Cubic spline, given point by point | [US3953111A](designs/US/3953/US3953111A/source.md), [US6295168B1](designs/US/6295/US6295168B1/source.md), [US6654183B2](designs/US/6654/US6654183B2/source.md) |
| Superconic | [US8717413B2](designs/US/8717/US8717413B2/source.md) |
| Anamorphic asphere, two radii and aspheric terms | [US4383740A](designs/US/4383/US4383740A/source.md), [US5587836A](designs/US/5587/US5587836A/source.md), [US5699194A](designs/US/5699/US5699194A/source.md), [US5710654A](designs/US/5710/US5710654A/source.md) (8 lenses), [US5734505A](designs/US/5734/US5734505A/source.md), [US5745295A](designs/US/5745/US5745295A/source.md) (9 lenses), [US5748378A](designs/US/5748/US5748378A/source.md) (2 lenses), [US5768025A](designs/US/5768/US5768025A/source.md) (13 lenses), [US5793339A](designs/US/5793/US5793339A/source.md) (12 lenses), [US5886824A](designs/US/5886/US5886824A/source.md) (3 lenses), [US5909317A](designs/US/5909/US5909317A/source.md) (12 lenses), [US5940218A](designs/US/5940/US5940218A/source.md) (7 lenses), [US6014261A](designs/US/6014/US6014261A/source.md) (14 lenses), [US6018423A](designs/US/6018/US6018423A/source.md) (10 lenses), [US6097542A](designs/US/6097/US6097542A/source.md), [US6201647B1](designs/US/6201/US6201647B1/source.md) (5 lenses), [US6447122B1](designs/US/6447/US6447122B1/source.md), [US6457834B1](designs/US/6457/US6457834B1/source.md), [US6760169B2](designs/US/6760/US6760169B2/source.md) (4 lenses), [US6829284B2](designs/US/6829/US6829284B2/source.md) (3 lenses), [US6926409B2](designs/US/6926/US6926409B2/source.md), [US7457044B2](designs/US/7457/US7457044B2/source.md) (3 lenses), [US12181673B2](designs/US/12181/US12181673B2/source.md) (2 lenses) |
| Cylinder or toroid | [US4033678A](designs/US/4033/US4033678A/source.md), [US4056307A](designs/US/4056/US4056307A/source.md), [US4318583A](designs/US/4318/US4318583A/source.md) (42 lenses), [US4390235A](designs/US/4390/US4390235A/source.md) (5 lenses), [US4443055A](designs/US/4443/US4443055A/source.md) (4 lenses), [US4447112A](designs/US/4447/US4447112A/source.md) (7 lenses), [US4571035A](designs/US/4571/US4571035A/source.md) (6 lenses), [US4756583A](designs/US/4756/US4756583A/source.md) (15 lenses), [US4786151A](designs/US/4786/US4786151A/source.md) (8 lenses), [US4818046A](designs/US/4818/US4818046A/source.md) (2 lenses), [US4846539A](designs/US/4846/US4846539A/source.md) (13 lenses), [US4882483A](designs/US/4882/US4882483A/source.md), [US4926195A](designs/US/4926/US4926195A/source.md) (4 lenses), [US4934772A](designs/US/4934/US4934772A/source.md) (16 lenses), [US5005928A](designs/US/5005/US5005928A/source.md) (16 lenses), [US5015050A](designs/US/5015/US5015050A/source.md) (35 lenses), [US5025268A](designs/US/5025/US5025268A/source.md), [US5031979A](designs/US/5031/US5031979A/source.md) (20 lenses), [US5052767A](designs/US/5052/US5052767A/source.md) (3 lenses), [US5062679A](designs/US/5062/US5062679A/source.md) (13 lenses), [US5064261A](designs/US/5064/US5064261A/source.md) (3 lenses), [US5087983A](designs/US/5087/US5087983A/source.md) (11 lenses), [US5111219A](designs/US/5111/US5111219A/source.md) (8 lenses), [US5128795A](designs/US/5128/US5128795A/source.md), [US5136412A](designs/US/5136/US5136412A/source.md) (4 lenses), [US5136418A](designs/US/5136/US5136418A/source.md) (7 lenses), [US5146360A](designs/US/5146/US5146360A/source.md) (3 lenses), [US5148304A](designs/US/5148/US5148304A/source.md) (6 lenses), [US5153767A](designs/US/5153/US5153767A/source.md) (4 lenses), [US5179465A](designs/US/5179/US5179465A/source.md) (3 lenses), [US5184223A](designs/US/5184/US5184223A/source.md) (2 lenses), [US5184880A](designs/US/5184/US5184880A/source.md) (2 lenses), [US5189546A](designs/US/5189/US5189546A/source.md) (2 lenses), [US5191474A](designs/US/5191/US5191474A/source.md) (3 lenses), [US5200850A](designs/US/5200/US5200850A/source.md) (7 lenses), [US5247385A](designs/US/5247/US5247385A/source.md) (23 lenses), [US5270850A](designs/US/5270/US5270850A/source.md) (2 lenses), [US5343325A](designs/US/5343/US5343325A/source.md) (5 lenses), [US5418639A](designs/US/5418/US5418639A/source.md) (3 lenses), [US5442477A](designs/US/5442/US5442477A/source.md) (5 lenses), [US5453870A](designs/US/5453/US5453870A/source.md) (5 lenses), [US5512949A](designs/US/5512/US5512949A/source.md), [US5541760A](designs/US/5541/US5541760A/source.md), [US5563729A](designs/US/5563/US5563729A/source.md) (8 lenses), [US5572353A](designs/US/5572/US5572353A/source.md) (5 lenses), [US5598205A](designs/US/5598/US5598205A/source.md), [US5646767A](designs/US/5646/US5646767A/source.md) (4 lenses), [US5652670A](designs/US/5652/US5652670A/source.md), [US5657146A](designs/US/5657/US5657146A/source.md), [US5673137A](designs/US/5673/US5673137A/source.md) (9 lenses), [US5680244A](designs/US/5680/US5680244A/source.md) (4 lenses), [US5684618A](designs/US/5684/US5684618A/source.md), [US5691835A](designs/US/5691/US5691835A/source.md) (8 lenses), [US5710654A](designs/US/5710/US5710654A/source.md) (8 lenses), [US5731908A](designs/US/5731/US5731908A/source.md), [US5737112A](designs/US/5737/US5737112A/source.md), [US5745277A](designs/US/5745/US5745277A/source.md) (3 lenses), [US5757533A](designs/US/5757/US5757533A/source.md) (24 lenses), [US5764399A](designs/US/5764/US5764399A/source.md) (2 lenses), [US5812181A](designs/US/5812/US5812181A/source.md) (2 lenses), [US5875051A](designs/US/5875/US5875051A/source.md) (8 lenses), [US5883732A](designs/US/5883/US5883732A/source.md) (3 lenses), [US5905597A](designs/US/5905/US5905597A/source.md) (6 lenses), [US5940200A](designs/US/5940/US5940200A/source.md) (4 lenses), [US5995131A](designs/US/5995/US5995131A/source.md) (5 lenses), [US6072636A](designs/US/6072/US6072636A/source.md) (2 lenses), [US6075638A](designs/US/6075/US6075638A/source.md) (4 lenses), [US6081386A](designs/US/6081/US6081386A/source.md), [US6104520A](designs/US/6104/US6104520A/source.md) (3 lenses), [US6133935A](designs/US/6133/US6133935A/source.md) (3 lenses), [US6144477A](designs/US/6144/US6144477A/source.md) (3 lenses), [US6166843A](designs/US/6166/US6166843A/source.md) (4 lenses), [US6188833B1](designs/US/6188/US6188833B1/source.md) (2 lenses), [US6201626B1](designs/US/6201/US6201626B1/source.md) (3 lenses), [US6307661B1](designs/US/6307/US6307661B1/source.md) (3 lenses), [US6310731B1](designs/US/6310/US6310731B1/source.md) (2 lenses), [US6388792B1](designs/US/6388/US6388792B1/source.md), [US6448998B1](designs/US/6448/US6448998B1/source.md) (2 lenses), [US6507444B2](designs/US/6507/US6507444B2/source.md) (8 lenses), [US6512636B2](designs/US/6512/US6512636B2/source.md) (2 lenses), [US6670980B1](designs/US/6670/US6670980B1/source.md) (4 lenses), [US6731417B2](designs/US/6731/US6731417B2/source.md) (2 lenses), [US6801375B2](designs/US/6801/US6801375B2/source.md) (5 lenses), [US6809861B2](designs/US/6809/US6809861B2/source.md), [US6829284B2](designs/US/6829/US6829284B2/source.md) (3 lenses), [US6831764B2](designs/US/6831/US6831764B2/source.md) (5 lenses), [US6853470B2](designs/US/6853/US6853470B2/source.md), [US6995920B2](designs/US/6995/US6995920B2/source.md) (6 lenses), [US7057781B2](designs/US/7057/US7057781B2/source.md) (4 lenses), [US7095563B2](designs/US/7095/US7095563B2/source.md) (2 lenses), [US7113344B2](designs/US/7113/US7113344B2/source.md) (2 lenses), [US7457044B2](designs/US/7457/US7457044B2/source.md) (2 lenses), [US8717413B2](designs/US/8717/US8717413B2/source.md), [US10175486B2](designs/US/10175/US10175486B2/source.md), [czt_spectCC](designs/collections/LensLibrary/czt_spectCC/lens.md), [US10928720B2](designs/US/10928/US10928720B2/source.md) (6 lenses), [US11187968B2](designs/US/11187/US11187968B2/source.md) (3 lenses), [US12181673B2](designs/US/12181/US12181673B2/source.md) |
| Diffractive surface | [US5260828A](designs/US/5260/US5260828A/source.md) (2 lenses), [US5268790A](designs/US/5268/US5268790A/source.md), [US5363235A](designs/US/5363/US5363235A/source.md) (2 lenses), [US5627679A](designs/US/5627/US5627679A/source.md), [US5629799A](designs/US/5629/US5629799A/source.md) (11 lenses), [US5631779A](designs/US/5631/US5631779A/source.md) (9 lenses), [US5636000A](designs/US/5636/US5636000A/source.md), [US5703721A](designs/US/5703/US5703721A/source.md) (2 lenses), [US5715090A](designs/US/5715/US5715090A/source.md) (2 lenses), [US5717525A](designs/US/5717/US5717525A/source.md), [US5731914A](designs/US/5731/US5731914A/source.md), [US5737120A](designs/US/5737/US5737120A/source.md), [US5742431A](designs/US/5742/US5742431A/source.md), [US5768025A](designs/US/5768/US5768025A/source.md) (9 lenses), [US5768030A](designs/US/5768/US5768030A/source.md), [US5818632A](designs/US/5818/US5818632A/source.md), [US5841586A](designs/US/5841/US5841586A/source.md) (2 lenses), [US5872658A](designs/US/5872/US5872658A/source.md), [US5880879A](designs/US/5880/US5880879A/source.md), [US5959785A](designs/US/5959/US5959785A/source.md) (9 lenses), [US5978132A](designs/US/5978/US5978132A/source.md) (3 lenses), [US5978145A](designs/US/5978/US5978145A/source.md) (5 lenses), [US5978153A](designs/US/5978/US5978153A/source.md) (2 lenses), [US5978159A](designs/US/5978/US5978159A/source.md) (16 lenses), [US5982544A](designs/US/5982/US5982544A/source.md) (4 lenses), [US6002519A](designs/US/6002/US6002519A/source.md) (5 lenses), [US6067196A](designs/US/6067/US6067196A/source.md), [US6069743A](designs/US/6069/US6069743A/source.md) (6 lenses), [US6078434A](designs/US/6078/US6078434A/source.md) (3 lenses), [US6081389A](designs/US/6081/US6081389A/source.md) (2 lenses), [US6101044A](designs/US/6101/US6101044A/source.md) (4 lenses), [US6130785A](designs/US/6130/US6130785A/source.md) (5 lenses), [US6141159A](designs/US/6141/US6141159A/source.md) (11 lenses), [US6147815A](designs/US/6147/US6147815A/source.md) (6 lenses), [US6154323A](designs/US/6154/US6154323A/source.md) (9 lenses), [US6181481B1](designs/US/6181/US6181481B1/source.md) (3 lenses), [US6201626B1](designs/US/6201/US6201626B1/source.md) (3 lenses), [US6215600B1](designs/US/6215/US6215600B1/source.md) (9 lenses), [US6219190B1](designs/US/6219/US6219190B1/source.md) (2 lenses), [US6236515B1](designs/US/6236/US6236515B1/source.md) (23 lenses), [US6285507B1](designs/US/6285/US6285507B1/source.md) (8 lenses), [US6313958B1](designs/US/6313/US6313958B1/source.md) (6 lenses), [US6373640B1](designs/US/6373/US6373640B1/source.md), [US6381079B1](designs/US/6381/US6381079B1/source.md) (4 lenses), [US6384985B1](designs/US/6384/US6384985B1/source.md) (4 lenses), [US6414798B1](designs/US/6414/US6414798B1/source.md) (4 lenses), [US6469836B1](designs/US/6469/US6469836B1/source.md) (4 lenses), [US6490102B1](designs/US/6490/US6490102B1/source.md) (2 lenses), [US6496310B2](designs/US/6496/US6496310B2/source.md) (2 lenses), [US6504975B1](designs/US/6504/US6504975B1/source.md), [US6522479B2](designs/US/6522/US6522479B2/source.md) (2 lenses), [US6577450B2](designs/US/6577/US6577450B2/source.md) (3 lenses), [US6606200B1](designs/US/6606/US6606200B1/source.md), [US6639737B2](designs/US/6639/US6639737B2/source.md) (7 lenses), [US6657791B2](designs/US/6657/US6657791B2/source.md) (4 lenses), [US6671104B2](designs/US/6671/US6671104B2/source.md) (4 lenses), [US6731417B2](designs/US/6731/US6731417B2/source.md), [US6785054B1](designs/US/6785/US6785054B1/source.md) (4 lenses), [US6829091B2](designs/US/6829/US6829091B2/source.md) (3 lenses), [US6829099B2](designs/US/6829/US6829099B2/source.md) (2 lenses), [US6870690B1](designs/US/6870/US6870690B1/source.md) (2 lenses), [US6876501B2](designs/US/6876/US6876501B2/source.md) (46 lenses), [US6898168B2](designs/US/6898/US6898168B2/source.md) (15 lenses), [US6903803B2](designs/US/6903/US6903803B2/source.md) (2 lenses), [US6903875B2](designs/US/6903/US6903875B2/source.md) (4 lenses), [US6980365B2](designs/US/6980/US6980365B2/source.md) (8 lenses), [US7012759B2](designs/US/7012/US7012759B2/source.md) (3 lenses), [US7088427B2](designs/US/7088/US7088427B2/source.md) (6 lenses), [US7133221B2](designs/US/7133/US7133221B2/source.md) (7 lenses), [US7136235B2](designs/US/7136/US7136235B2/source.md), [US7453642B2](designs/US/7453/US7453642B2/source.md) (2 lenses), [US7583449B2](designs/US/7583/US7583449B2/source.md) (2 lenses), [US7616385B2](designs/US/7616/US7616385B2/source.md), [US7848027B2](designs/US/7848/US7848027B2/source.md) (3 lenses), [US8451546B2](designs/US/8451/US8451546B2/source.md) (5 lenses), [US9030750B2](designs/US/9030/US9030750B2/source.md) (5 lenses), [US9134520B2](designs/US/9134/US9134520B2/source.md) (8 lenses), [US9268115B2](designs/US/9268/US9268115B2/source.md) (2 lenses), [US9341832B2](designs/US/9341/US9341832B2/source.md) (2 lenses), [US9366850B2](designs/US/9366/US9366850B2/source.md) (4 lenses), [US10545335B2](designs/US/10545/US10545335B2/source.md), [US10678031B2](designs/US/10678/US10678031B2/source.md) (3 lenses), [US11119298B2](designs/US/11119/US11119298B2/source.md) (8 lenses) |
| Grating | [Montero-Orille2011](designs/collections/LensLibrary/Montero-Orille2011/lens.md), [czt_spect](designs/collections/LensLibrary/czt_spect/lens.md), [czt_spectCC](designs/collections/LensLibrary/czt_spectCC/lens.md), [echelle_spect_amici1](designs/collections/LensLibrary/echelle_spect_amici1/lens.md), [echelle_spect_amici2](designs/collections/LensLibrary/echelle_spect_amici2/lens.md), [echelle_spect_prism](designs/collections/LensLibrary/echelle_spect_prism/lens.md), [echelle_spect_startpoint](designs/collections/LensLibrary/echelle_spect_startpoint/lens.md), [spherical_grating_spectrometer](designs/collections/LensLibrary/spherical_grating_spectrometer/lens.md), [toroidal_grating_spectrometer](designs/collections/LensLibrary/toroidal_grating_spectrometer/lens.md), [US11788958B2](designs/US/11788/US11788958B2/source.md) (4 lenses) |
| Gradient index | [US4101196A](designs/US/4101/US4101196A/source.md) (2 lenses), [US4457590A](designs/US/4457/US4457590A/source.md) (29 lenses), [US4668055A](designs/US/4668/US4668055A/source.md) (2 lenses), [US4684221A](designs/US/4684/US4684221A/source.md) (14 lenses), [US4701032A](designs/US/4701/US4701032A/source.md) (64 lenses), [US4702568A](designs/US/4702/US4702568A/source.md) (3 lenses), [US4730905A](designs/US/4730/US4730905A/source.md) (3 lenses), [US4730906A](designs/US/4730/US4730906A/source.md) (2 lenses), [US4755029A](designs/US/4755/US4755029A/source.md) (18 lenses), [US4755039A](designs/US/4755/US4755039A/source.md) (7 lenses), [US4758071A](designs/US/4758/US4758071A/source.md) (15 lenses), [US4762403A](designs/US/4762/US4762403A/source.md) (20 lenses), [US4772105A](designs/US/4772/US4772105A/source.md) (11 lenses), [US4776679A](designs/US/4776/US4776679A/source.md) (5 lenses), [US4810070A](designs/US/4810/US4810070A/source.md) (2 lenses), [US4830476A](designs/US/4830/US4830476A/source.md) (5 lenses), [US4840467A](designs/US/4840/US4840467A/source.md) (3 lenses), [US4842386A](designs/US/4842/US4842386A/source.md) (4 lenses), [US4848882A](designs/US/4848/US4848882A/source.md) (27 lenses), [US4852981A](designs/US/4852/US4852981A/source.md) (7 lenses), [US4883346A](designs/US/4883/US4883346A/source.md) (19 lenses), [US4907866A](designs/US/4907/US4907866A/source.md) (6 lenses), [US4930880A](designs/US/4930/US4930880A/source.md) (4 lenses), [US4953957A](designs/US/4953/US4953957A/source.md) (3 lenses), [US4963010A](designs/US/4963/US4963010A/source.md) (5 lenses), [US4976521A](designs/US/4976/US4976521A/source.md) (5 lenses), [US4998807A](designs/US/4998/US4998807A/source.md) (6 lenses), [US5004328A](designs/US/5004/US5004328A/source.md), [US5011272A](designs/US/5011/US5011272A/source.md) (9 lenses), [US5029994A](designs/US/5029/US5029994A/source.md) (12 lenses), [US5032012A](designs/US/5032/US5032012A/source.md) (8 lenses), [US5046833A](designs/US/5046/US5046833A/source.md) (5 lenses), [US5050970A](designs/US/5050/US5050970A/source.md) (10 lenses), [US5054898A](designs/US/5054/US5054898A/source.md) (10 lenses), [US5080473A](designs/US/5080/US5080473A/source.md), [US5117308A](designs/US/5117/US5117308A/source.md) (4 lenses), [US5117309A](designs/US/5117/US5117309A/source.md) (10 lenses), [US5128805A](designs/US/5128/US5128805A/source.md) (3 lenses), [US5157550A](designs/US/5157/US5157550A/source.md) (9 lenses), [US5172272A](designs/US/5172/US5172272A/source.md) (7 lenses), [US5184251A](designs/US/5184/US5184251A/source.md) (4 lenses), [US5221996A](designs/US/5221/US5221996A/source.md) (4 lenses), [US5235464A](designs/US/5235/US5235464A/source.md) (2 lenses), [US5268791A](designs/US/5268/US5268791A/source.md) (4 lenses), [US5313328A](designs/US/5313/US5313328A/source.md) (4 lenses), [US5321552A](designs/US/5321/US5321552A/source.md) (4 lenses), [US5359456A](designs/US/5359/US5359456A/source.md) (36 lenses), [US5361167A](designs/US/5361/US5361167A/source.md) (6 lenses), [US5377047A](designs/US/5377/US5377047A/source.md), [US5457576A](designs/US/5457/US5457576A/source.md), [US5523885A](designs/US/5523/US5523885A/source.md) (7 lenses), [US5579168A](designs/US/5579/US5579168A/source.md) (6 lenses), [US5680254A](designs/US/5680/US5680254A/source.md) (24 lenses), [US5768025A](designs/US/5768/US5768025A/source.md) (4 lenses), [US5805345A](designs/US/5805/US5805345A/source.md) (29 lenses), [US5808811A](designs/US/5808/US5808811A/source.md) (5 lenses), [US5841586A](designs/US/5841/US5841586A/source.md) (16 lenses), [US5923478A](designs/US/5923/US5923478A/source.md), [US5940200A](designs/US/5940/US5940200A/source.md) (5 lenses), [US5973849A](designs/US/5973/US5973849A/source.md) (9 lenses), [US5973850A](designs/US/5973/US5973850A/source.md) (50 lenses), [US5978154A](designs/US/5978/US5978154A/source.md) (4 lenses), [US5986817A](designs/US/5986/US5986817A/source.md) (7 lenses), [US5995295A](designs/US/5995/US5995295A/source.md) (12 lenses), [US5999327A](designs/US/5999/US5999327A/source.md) (4 lenses), [US6031668A](designs/US/6031/US6031668A/source.md) (14 lenses), [US6043938A](designs/US/6043/US6043938A/source.md) (8 lenses), [US6057968A](designs/US/6057/US6057968A/source.md) (6 lenses), [US6130787A](designs/US/6130/US6130787A/source.md) (6 lenses), [US6141084A](designs/US/6141/US6141084A/source.md) (4 lenses), [US6163411A](designs/US/6163/US6163411A/source.md) (4 lenses), [US6166862A](designs/US/6166/US6166862A/source.md), [US6252722B1](designs/US/6252/US6252722B1/source.md) (14 lenses), [US6384985B1](designs/US/6384/US6384985B1/source.md) (4 lenses), [US6519098B2](designs/US/6519/US6519098B2/source.md) (16 lenses) |
| Ideal lens (stands for unknown optics) | [US2050024A](designs/US/2050/US2050024A/source.md), [US5991089A](designs/US/5991/US5991089A/source.md), [US6023375A](designs/US/6023/US6023375A/source.md) (3 lenses), [US6324014B1](designs/US/6324/US6324014B1/source.md) (3 lenses), [US6643062B1](designs/US/6643/US6643062B1/source.md) (4 lenses), [US6798586B1](designs/US/6798/US6798586B1/source.md) (3 lenses), [dblamici_prism_spect1](designs/collections/LensLibrary/dblamici_prism_spect1/lens.md), [dblamici_prism_spect2](designs/collections/LensLibrary/dblamici_prism_spect2/lens.md), [echelle_spect_amici1](designs/collections/LensLibrary/echelle_spect_amici1/lens.md), [echelle_spect_amici2](designs/collections/LensLibrary/echelle_spect_amici2/lens.md), [echelle_spect_prism](designs/collections/LensLibrary/echelle_spect_prism/lens.md), [echelle_spect_startpoint](designs/collections/LensLibrary/echelle_spect_startpoint/lens.md), [prism_spect](designs/collections/LensLibrary/prism_spect/lens.md) |

<!-- end of rare -->

Round aspheres that packages handle wrong more often than others:

<!-- extremes -->

| what | lenses | a short example |
|---|---:|---:|
| An r<sup>3</sup> term | 1,092 | [US6424468B1 embodiment-4](designs/US/6424/US6424468B1/embodiment-4/lens.md) |
| An r<sup>2</sup> term, which changes the focal length | 129 | [US7136226B2 example-2](designs/US/7136/US7136226B2/example-2/lens.md) |
| An r<sup>1</sup> term, a point in the middle | 0 |  |
| Even powers above r<sup>16</sup>, the last one of Zemax's Even Asphere | 2,311 | [US10012819B2 embodiment-2](designs/US/10012/US10012819B2/embodiment-2/lens.md) |
| Odd powers, and some above r<sup>8</sup>, the last one of Zemax's Odd Asphere | 1,404 | [US8238037B2 example-2](designs/US/8238/US8238037B2/example-2/lens.md) |
| A conic constant above 50 or below -50 | 5,300 | [US10302906B2 embodiment-2](designs/US/10302/US10302906B2/embodiment-2/lens.md) |
| Aspheric terms, but no conic constant other than 0 | 7,079 | [US4270837A fig-3](designs/US/4270/US4270837A/fig-3/lens.md) |

| record | value | lens |
|---|---:|---:|
| Highest even power | r<sup>40</sup> | [US5013143A fig-9](designs/US/5013/US5013143A/fig-9/lens.md) |
| Highest power in a lens with odd powers | r<sup>22</sup> | [US12817152B2 example-2](designs/US/12817/US12817152B2/example-2/lens.md) |
| Most terms on one surface | 20 | [US12817152B2 example-2](designs/US/12817/US12817152B2/example-2/lens.md) |
| Most aspheric surfaces | 22 | [US12554099B2 embodiment-1](designs/US/12554/US12554099B2/embodiment-1/lens.md) |
| Oldest patent with aspheric terms | 1975 | [US3864026A example-2](designs/US/3864/US3864026A/example-2/lens.md) |

<!-- end of extremes -->

## Traps when reading patents

- **K or 1+K.** Look inside the square root. With 1 − (1+K) c² r² a sphere has K = 0, with 1 − K c² r² it has K = 1. The
  letter (K, κ, ε, P, KA) says nothing. In a search through the texts of 12,990 US patents in December 2026, the formula could be read by a
  program in about 7,280, and about one in six of those had the second form. Fujifilm nearly always uses it.
- **Normalized radius.** If the terms are powers of r / r_norm, they mean nothing without r_norm. Many patents with Zernike
  terms forget to print it.
- **Numbering of Zernike terms.** Fringe, Noll and OSA give the same shapes other numbers and other factors.
- **Terms that cancel.** At the edge of a strong asphere single terms can be thousands of times larger than their sum. So
  copy every printed digit, and never round coefficients.
- **More than one crossing.** Past the edge of the real glass the formula can bend back, and a ray meets it a second time. A
  package that takes the wrong crossing gives a wrong result, sometimes without a warning.
- **Diffractive surfaces of microscope objectives** are printed as a layer without thickness and with the index 10001. Its
  small aspheric terms, starting with r², do the work of the grating.

## What these counts don't show

- The lenses come from patents that a program could read. Older patents have no text of their tables, so before 2001
  only a few are here, mostly without aspheres. The first aspheres are much older than the first one in the table.
- Nearly all are US patents about imaging lenses. Mirrors, eyeglasses, scanners and lighting are rare here, and with them
  toroids and freeform surfaces.
- One patent can have ten similar lenses. The column "sources" in the first table counts each patent once.
- The year is that of publication. The application is usually some years older.
