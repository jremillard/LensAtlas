# Lithography lens for 193 nm, NA 0.9, table 5

- lens: US6646718B2/table-5
- source: US6646718B2
- example: Table 5, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.9
- wavelength_um: 0.193304
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 193 nm, by Carl Zeiss,
from the patent "Projection objective having adjacently mounted aspheric lens surfaces". Pairs of
aspheric surfaces face each other, which allows a high numerical aperture at a short length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1, in a medium 0.999982.
- Stop: surface 44.
- Numerical aperture at the object 0.225.
- Field: image heights up to 13.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 0.999982 |  |
| 2 | 1062.826934956 | 17.734965551 | 1.56028895 | asphere |
| 3 | -280.649155373 | 9.921059017 | 0.999712 |  |
| 4 | -198.612797944 | 9.733545477 | 1.56028895 |  |
| 5 | -157.546275141 | 15.41740786 | 0.999712 |  |
| 6 | -400.277413338 | 11.803054495 | 1.56028895 |  |
| 7 | -182.515287485 | 19.059582585 | 0.999712 |  |
| 8 | -86.486413985 | 9 | 1.56028895 |  |
| 9 | -79.976798205 | 3.314115561 | 0.999712 | asphere |
| 10 | -102.262183494 | 6 | 1.56028895 | asphere |
| 11 | -275.242312561 | 7.844485351 | 0.999712 |  |
| 12 | -191.274205909 | 6 | 1.56028895 |  |
| 13 | 180.723494008 | 40.175681177 | 0.999712 |  |
| 14 | -108.539011643 | 6 | 1.56028895 |  |
| 15 | 10000 | 23.009626916 | 0.999712 | asphere |
| 16 | -481.040730284 | 35.657298256 | 1.56028895 |  |
| 17 | -165.828518942 | 0.7 | 0.999712 |  |
| 18 | -5243.952853546 | 59.233771719 | 1.56028895 | asphere |
| 19 | -218.541408733 | 2.123657562 | 0.999712 |  |
| 20 | -402.136827778 | 25 | 1.56028895 |  |
| 21 | -276.854279724 | 1.637353303 | 0.999712 |  |
| 22 | 796.304534481 | 36.805305429 | 1.56028895 |  |
| 23 | 2360.950907095 | 10.808883416 | 0.999712 |  |
| 24 | 2256.926430541 | 60.789786196 | 1.56028895 |  |
| 25 | -336.450738373 | 0.80167691 | 0.999712 |  |
| 26 | 161.617552542 | 66.152351274 | 1.56028895 |  |
| 27 | -6835.350709889 | 0.744366824 | 0.999712 | asphere |
| 28 | 2851.162473443 | 8 | 1.56028895 |  |
| 29 | 173.208226906 | 18.750820117 | 0.999712 |  |
| 30 | 318.351302869 | 8 | 1.56028895 |  |
| 31 | 214.643166184 | 38.151364608 | 0.999712 |  |
| 32 | -261.54991546 | 6 | 1.56028895 |  |
| 33 | 119.510683982 | 66.550546342 | 0.999712 | asphere |
| 34 | -126.322271364 | 6 | 1.56028895 |  |
| 35 | 1722.207555551 | 24.185704173 | 0.999712 |  |
| 36 | -506.819064828 | 30.98896027 | 1.56028895 |  |
| 37 | -242.042046428 | 0.7 | 0.999712 |  |
| 38 | -728.789614455 | 30.297084361 | 1.56028895 |  |
| 39 | -269.518093553 | 0.7 | 0.999712 |  |
| 40 | -1024.754284774 | 27.30692344 | 1.56028895 |  |
| 41 | -361.037355343 | 0.7 | 0.999712 |  |
| 42 | 929.096482269 | 49.082091976 | 1.56028895 |  |
| 43 | -497.886578908 | 15 | 0.999712 |  |
| 44 | infinity | -10 | 0.999712 | stop |
| 45 | 352.973470359 | 22.73547973 | 1.56028895 | asphere |
| 46 | 529.864238 | 1.119499649 | 0.999712 |  |
| 47 | 422.7186814 | 57.532074113 | 1.56028895 |  |
| 48 | -733.230538894 | 37.317449332 | 0.999712 |  |
| 49 | -261.165349728 | 15 | 1.56028895 |  |
| 50 | -292.119447959 | 18.962883498 | 0.999712 | asphere |
| 51 | -226.263316842 | 19.009003051 | 1.56028895 | asphere |
| 52 | -231.163516914 | 0.7 | 0.999712 |  |
| 53 | 245.306778718 | 23.024380018 | 1.56028895 |  |
| 54 | 403.694577141 | 0.7 | 0.999712 |  |
| 55 | 132.188567375 | 28.647981266 | 1.56028895 |  |
| 56 | 199.679919884 | 0.70001935 | 0.999712 |  |
| 57 | 138.967602414 | 36.537553325 | 1.56028895 |  |
| 58 | 1194.093826692 | 8.108769689 | 0.999712 | asphere |
| 59 | infinity | 25.923824338 | 1.50143563 |  |
| 60 | infinity | 5 | 0.999982 |  |
| 61 | infinity | 25 | 1.50143563 |  |
| 62 | infinity | 10 | 0.999982 |  |

The number in the material column is the index at 193.3 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 7.79889739E-08 | 5.96475035E-13 | 5.73397945E-17 | 5.38600405E-20 | -2.08145188E-23 | 4.05094979E-27 | -3.79132983E-31 |
| 9 | -1.3308 | -2.4663345E-07 | 1.00446806E-11 | -7.00686898E-15 | 9.90840734E-19 | -1.31781718E-22 | 9.28901869E-27 | -6.52628587E-31 |
| 10 | -1.1513 | 8.27765089E-08 | 7.00992841E-12 | -5.19825762E-15 | 8.12467102E-19 | -8.31805913E-23 | 2.18925711E-27 | 1.11778799E-31 |
| 15 | 0 | 8.2282938E-08 | -9.72735758E-12 | 3.85643753E-16 | 1.01114314E-20 | -3.91221853E-24 | 3.39732781E-28 | -1.20135313E-32 |
| 18 | 0 | 4.14637283E-09 | -2.13253257E-13 | -2.08003643E-18 | -7.83152213E-23 | 5.30015388E-27 | -2.59321154E-33 | -3.37000758E-36 |
| 27 | 0 | 1.39567662E-08 | -2.05760928E-13 | -1.2991999E-17 | 1.00302455E-21 | -5.58828742E-26 | 1.79594589E-30 | -2.49374487E-35 |
| 33 | 0 | -1.82058286E-08 | -4.8741047E-12 | -5.89919068E-17 | -4.04061992E-21 | -6.60202054E-25 | 9.31855676E-29 | -7.48573635E-33 |
| 45 | -0.0071 | 1.64455895E-10 | -7.76483415E-15 | 8.29256873E-21 | -5.46990406E-25 | 3.42070772E-28 | -8.24545949E-33 | 2.57783363E-37 |
| 50 | 0 | 1.18780021E-10 | -1.18823445E-14 | -1.80162246E-19 | 4.08343213E-23 | -1.42735407E-27 | 2.34804331E-32 | -3.79018523E-37 |
| 51 | 0 | -2.15560895E-10 | 2.44929281E-14 | 1.12359306E-18 | -1.2974991E-23 | -1.00106399E-27 | 1.88165471E-32 | -2.01557723E-37 |
| 58 | 0 | 2.73896476E-08 | 6.17281255E-13 | -1.75474902E-16 | 1.56329449E-20 | -8.82259694E-25 | 2.92948124E-29 | -4.0105577E-34 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.9. The one at the object is
  calculated with the magnification.
- Field: 8 mm x 26 mm on the wafer. Half the diagonal is 13.6 mm.
- Stop: the text puts the diaphragm in this group of lenses. The table does not mark it. Surface
  44 is the only plane there without glass, so it is taken.
- Some spaces are filled with helium or thin air, with an index a little below that of normal air.
  The material column gives the index.
- The term A12 of surface 15 stands in the patent under the label 05 instead of C5.
- With NA 0.9 the path difference on the axis is 0.004 of a wavelength, and rays traced from
  object points up to the edge give a sharp picture, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
- A12 of surface 15: the text of the patent has the name 05 in place of C5. With this term the blur
  at the edge of the field is 0.01 um.
