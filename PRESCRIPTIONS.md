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
| XY polynomial | conic + sum of C xᵐ yⁿ, with r² = x² + y² | `x^2 y^1` … |
| Zernike | conic + sum of C Z(r / r_norm, angle) | `Z5` …, `r_norm`, `order` |

- **K is 0 for a sphere, −1 for a parabola.** LensAtlas always writes it this way, whatever the patent does.
- r is a distance, so it is never negative. This matters for the odd powers.
- Coefficients have the unit that makes z come out in mm.
- If one lens needs another formula or another sign, its section Conventions says so. That section always wins.

## How often each form occurs

<!-- forms -->

| form | lenses | share | sources | published |
|---|---:|---:|---:|---:|
| Spheres and planes, nothing else | 2,747 | 18% | 1,098 | 1894 to 2026 |
| Conic constant, on any surface | 9,529 | 64% | 2,400 | 1981 to 2026 |
| Even powers of r | 12,182 | 81% | 2,916 | 1982 to 2026 |
| Odd powers of r | 1,179 | 8% | 292 | 2003 to 2026 |
| XY polynomial | 5 | under 1% | 4 | 2014 to 2017 |
| Cylinder or toroid | 5 | under 1% | 3 | 1998 to 2001 |
| Diffractive surface | 23 | under 1% | 6 | 1999 to 2016 |
| Grating | 9 | under 1% | 9 |  |
| Gradient index | 2 | under 1% | 1 | 1993 |
| Ideal lens (stands for unknown optics) | 8 | under 1% | 8 | 1936 |

A lens counts in every form it has, so the shares add up to more than 100%. 14,943 of 14,990 lenses need nothing but spheres, conics, even powers and odd powers.

<!-- end of forms -->

## How the forms changed over time

Only patents, by the year they were published. A lens is in one column only, that of its most unusual form. "Other" are
cylinders, toroids, diffractive surfaces, gradient index and ideal lenses.

<!-- kinds -->

![Share of each kind by period](catalog/prescriptions-kinds.svg)

| published | spheres only | conic only | even asphere | odd asphere | other | Forbes Q | freeform | lenses |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| before 1970 | 226 | 0 | 0 | 0 | 1 | 0 | 0 | 227 |
| 1970 to 1979 | 145 | 0 | 0 | 0 | 0 | 0 | 0 | 145 |
| 1980 to 1989 | 180 | 1 | 7 | 0 | 0 | 0 | 0 | 188 |
| 1990 to 1994 | 53 | 4 | 17 | 0 | 2 | 0 | 0 | 76 |
| 1995 to 1999 | 127 | 0 | 15 | 0 | 3 | 0 | 0 | 145 |
| 2000 to 2004 | 105 | 0 | 31 | 1 | 2 | 0 | 0 | 139 |
| 2005 to 2009 | 174 | 0 | 354 | 14 | 0 | 0 | 0 | 542 |
| 2010 to 2014 | 422 | 5 | 2,479 | 146 | 3 | 0 | 1 | 3,056 |
| 2015 to 2019 | 614 | 1 | 3,889 | 644 | 19 | 0 | 4 | 5,171 |
| 2020 to 2024 | 467 | 1 | 3,026 | 242 | 0 | 0 | 0 | 3,736 |
| since 2025 | 222 | 0 | 1,179 | 132 | 0 | 0 | 0 | 1,533 |

<!-- end of kinds -->

## How the highest power changed over time

Lenses with at least one aspheric term. For freeform surfaces the power is the sum of both, so x² y⁴ counts as 6. Qcon
terms count as the power they contain. "Middle lens" is the median: half of the lenses are at or below it.

<!-- orders -->

![Highest power by period](catalog/prescriptions-orders.svg)

| published | up to r<sup>8</sup> | r<sup>10</sup> | r<sup>12</sup>, r<sup>14</sup> | r<sup>16</sup> | r<sup>18</sup>, r<sup>20</sup> | above r<sup>20</sup> | middle lens | highest | aspheric surfaces, middle lens |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1980 to 1989 | 3 | 4 | 0 | 0 | 0 | 0 | r<sup>10</sup> | r<sup>10</sup> | 1 |
| 1990 to 1994 | 5 | 12 | 0 | 0 | 0 | 0 | r<sup>10</sup> | r<sup>10</sup> | 1 |
| 1995 to 1999 | 2 | 10 | 4 | 0 | 0 | 0 | r<sup>10</sup> | r<sup>14</sup> | 1 |
| 2000 to 2004 | 12 | 17 | 3 | 0 | 0 | 0 | r<sup>10</sup> | r<sup>12</sup> | 2 |
| 2005 to 2009 | 68 | 205 | 83 | 3 | 9 | 0 | r<sup>10</sup> | r<sup>20</sup> | 4 |
| 2010 to 2014 | 326 | 967 | 748 | 548 | 39 | 1 | r<sup>12</sup> | r<sup>40</sup> | 6 |
| 2015 to 2019 | 514 | 873 | 1,069 | 1,746 | 354 | 0 | r<sup>14</sup> | r<sup>20</sup> | 8 |
| 2020 to 2024 | 171 | 352 | 321 | 1,059 | 1,263 | 102 | r<sup>16</sup> | r<sup>30</sup> | 12 |
| since 2025 | 60 | 205 | 262 | 165 | 314 | 305 | r<sup>16</sup> | r<sup>30</sup> | 7 |

<!-- end of orders -->

Part of this growth comes from the mix, because more and more of the patents are about phone lenses. So here is the
highest power of the middle lens for each kind of lens. Cells with fewer than 10 lenses are empty.

<!-- uses -->

| middle lens | 2005 to 2009 | 2010 to 2014 | 2015 to 2019 | 2020 to 2024 | since 2025 |
|---|---:|---:|---:|---:|---:|
| miniature camera lens | r<sup>12</sup> | r<sup>16</sup> | r<sup>16</sup> | r<sup>20</sup> | r<sup>26</sup> |
| zoom lens | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>12</sup> | r<sup>12</sup> |
| wide-angle and fisheye | r<sup>10</sup> | r<sup>10</sup> | r<sup>14</sup> | r<sup>20</sup> | r<sup>20</sup> |
| camera lens, normal field | r<sup>10</sup> | r<sup>10</sup> | r<sup>10</sup> | r<sup>14</sup> | r<sup>14</sup> |

<!-- end of uses -->

## Who uses what

Owners with at least 100 aspheric lenses. Companies that merged or changed their name are counted together.

<!-- owners -->

| owner | aspheric lenses | middle lens | above r<sup>20</sup> | odd powers | use a conic constant |
|---|---:|---:|---:|---:|---:|
| Largan | 3,367 | r<sup>16</sup> | 332 | 5 | 99% |
| Canon | 1,523 | r<sup>10</sup> | 0 | 146 | 59% |
| AAC and Raytech | 1,226 | r<sup>16</sup> | 28 | 0 | 100% |
| Fujifilm and Fujinon | 1,201 | r<sup>16</sup> | 2 | 964 | 58% |
| Olympus | 1,138 | r<sup>10</sup> | 0 | 0 | 54% |
| Panasonic | 544 | r<sup>12</sup> | 0 | 0 | 49% |
| Nikon | 506 | r<sup>10</sup> | 0 | 9 | 65% |
| Kantatsu | 337 | r<sup>16</sup> | 0 | 0 | 95% |
| Samsung | 245 | r<sup>12</sup> | 34 | 0 | 85% |
| Konica Minolta | 236 | r<sup>12</sup> | 1 | 0 | 78% |
| Sony | 200 | r<sup>10</sup> | 0 | 15 | 50% |
| Ricoh | 159 | r<sup>10</sup> | 0 | 0 | 18% |
| Hoya and Pentax | 147 | r<sup>10</sup> | 0 | 12 | 49% |
| Sunny | 117 | r<sup>20</sup> | 3 | 0 | 98% |
| others | 1,258 | r<sup>16</sup> | 8 | 28 | 88% |

<!-- end of owners -->

## Lenses for testing a package

Forms that are rare here. They are the best tests for a package that says it supports them.

<!-- rare -->

| form | where |
|---|---|
| XY polynomial | [US8810903B2](designs/US/8810/US8810903B2/source.md), [US9268122B2](designs/US/9268/US9268122B2/source.md), [US9268123B2](designs/US/9268/US9268123B2/source.md) (2 lenses), [US9703084B2](designs/US/9703/US9703084B2/source.md) |
| Cylinder or toroid | [US5764399A](designs/US/5764/US5764399A/source.md) (2 lenses), [US6310731B1](designs/US/6310/US6310731B1/source.md) (2 lenses), [czt_spectCC](designs/collections/LensLibrary/czt_spectCC/lens.md) |
| Diffractive surface | [US5880879A](designs/US/5880/US5880879A/source.md), [US7848027B2](designs/US/7848/US7848027B2/source.md) (3 lenses), [US9030750B2](designs/US/9030/US9030750B2/source.md) (5 lenses), [US9134520B2](designs/US/9134/US9134520B2/source.md) (8 lenses), [US9341832B2](designs/US/9341/US9341832B2/source.md) (2 lenses), [US9366850B2](designs/US/9366/US9366850B2/source.md) (4 lenses) |
| Grating | [Montero-Orille2011](designs/collections/LensLibrary/Montero-Orille2011/lens.md), [czt_spect](designs/collections/LensLibrary/czt_spect/lens.md), [czt_spectCC](designs/collections/LensLibrary/czt_spectCC/lens.md), [echelle_spect_amici1](designs/collections/LensLibrary/echelle_spect_amici1/lens.md), [echelle_spect_amici2](designs/collections/LensLibrary/echelle_spect_amici2/lens.md), [echelle_spect_prism](designs/collections/LensLibrary/echelle_spect_prism/lens.md), [echelle_spect_startpoint](designs/collections/LensLibrary/echelle_spect_startpoint/lens.md), [spherical_grating_spectrometer](designs/collections/LensLibrary/spherical_grating_spectrometer/lens.md), [toroidal_grating_spectrometer](designs/collections/LensLibrary/toroidal_grating_spectrometer/lens.md) |
| Gradient index | [US5235464A](designs/US/5235/US5235464A/source.md) (2 lenses) |
| Ideal lens (stands for unknown optics) | [US2050024A](designs/US/2050/US2050024A/source.md), [dblamici_prism_spect1](designs/collections/LensLibrary/dblamici_prism_spect1/lens.md), [dblamici_prism_spect2](designs/collections/LensLibrary/dblamici_prism_spect2/lens.md), [echelle_spect_amici1](designs/collections/LensLibrary/echelle_spect_amici1/lens.md), [echelle_spect_amici2](designs/collections/LensLibrary/echelle_spect_amici2/lens.md), [echelle_spect_prism](designs/collections/LensLibrary/echelle_spect_prism/lens.md), [echelle_spect_startpoint](designs/collections/LensLibrary/echelle_spect_startpoint/lens.md), [prism_spect](designs/collections/LensLibrary/prism_spect/lens.md) |

<!-- end of rare -->

Round aspheres that packages handle wrong more often than others:

<!-- extremes -->

| what | lenses | a short example |
|---|---:|---:|
| An r<sup>3</sup> term | 849 | [US9804369B2 embodiment-1](designs/US/9804/US9804369B2/embodiment-1/lens.md) |
| An r<sup>2</sup> term, which changes the focal length | 1 | [US7023622B2 table-5](designs/US/7023/US7023622B2/table-5/lens.md) |
| An r<sup>1</sup> term, a point in the middle | 0 |  |
| Even powers above r<sup>16</sup>, the last one of Zemax's Even Asphere | 1,985 | [US10012819B2 embodiment-2](designs/US/10012/US10012819B2/embodiment-2/lens.md) |
| Odd powers, and some above r<sup>8</sup>, the last one of Zemax's Odd Asphere | 1,126 | [US8988587B2 example-1](designs/US/8988/US8988587B2/example-1/lens.md) |
| A conic constant above 50 or below -50 | 4,296 | [US5251063A table-4](designs/US/5251/US5251063A/table-4/lens.md) |
| Aspheric terms, but no conic constant other than 0 | 2,695 | [US4934797A example-1](designs/US/4934/US4934797A/example-1/lens.md) |

| record | value | lens |
|---|---:|---:|
| Highest even power | r<sup>40</sup> | [US8780458B2 example-6](designs/US/8780/US8780458B2/example-6/lens.md) |
| Highest power in a lens with odd powers | r<sup>22</sup> | [US12817152B2 example-2](designs/US/12817/US12817152B2/example-2/lens.md) |
| Most terms on one surface | 20 | [US12817152B2 example-2](designs/US/12817/US12817152B2/example-2/lens.md) |
| Most aspheric surfaces | 22 | [US12554099B2 embodiment-1](designs/US/12554/US12554099B2/embodiment-1/lens.md) |
| Oldest patent with aspheric terms | 1982 | [US4342503A table-1](designs/US/4342/US4342503A/table-1/lens.md) |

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
