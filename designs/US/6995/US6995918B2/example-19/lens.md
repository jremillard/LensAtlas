# Lithography lens with four mirrors on one axis for 157 nm, 5 times smaller, NA 0.6

- lens: US6995918B2/example-19
- source: US6995918B2
- example: Example 19, Table 19, FIG. 26, in text.md
- type: lithography, mirrors and lenses
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Four mirrors and 10 lenses of calcium fluoride stand on
one straight axis. The field is an arc beside the axis, so the light passes beside the first mirror,
and no beam splitter is needed. An image is made on the way and focused on the wafer by the last
group of lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 51 from surface 1.
- Stop: surface 19.
- Numerical aperture at the object 0.12.
- Field: image heights up to 14.
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 351.655 | 16.754 | CaF2 |  |
| 2 | sphere | -8365.385 | 1.5 | air |  |
| 3 | even asphere | 200.954 | 22.369 | CaF2 |  |
| 4 | sphere | 591.866 | 247.671 | air |  |
| 5 | even asphere | -88.814 | 15 | CaF2 |  |
| 6 | sphere | -402.056 | 7 | air |  |
| 7 | even asphere | -151.144 | -7 | mirror | concave mirror |
| 8 | sphere | -402.056 | -15 | CaF2 |  |
| 9 | even asphere | -88.814 | -240.671 | air |  |
| 10 | even asphere | 1366.187 | 349.374 | mirror | concave mirror |
| 11 | sphere | 19831.441 | 26.737 | CaF2 |  |
| 12 | sphere | -735.739 | 244.705 | air |  |
| 13 | even asphere | -566.816 | -219.048 | mirror | concave mirror |
| 14 | even asphere | -133.579 | -14.51 | CaF2 |  |
| 15 | sphere | -205.618 | -1.148 | air |  |
| 16 | even asphere | -202.153 | 1.148 | mirror | convex mirror |
| 17 | sphere | -205.618 | 14.51 | CaF2 |  |
| 18 | even asphere | -133.579 | 224.997 | air |  |
| 19 | sphere | infinity | -4.929 | air | stop |
| 20 | sphere | -119.907 | 20.312 | CaF2 |  |
| 21 | even asphere | -246.626 | 7.094 | air |  |
| 22 | sphere | 153.705 | 24.772 | CaF2 |  |
| 23 | even asphere | -385.679 | 18.913 | air |  |
| 24 | even asphere | 97.386 | 43.291 | CaF2 |  |
| 25 | sphere | 177.767 | 7.651 | air |  |
| 26 | even asphere | 95.442 | 31.717 | CaF2 |  |
| 27 | sphere | 364.058 | 6.848 | air |  |
| 28 | even asphere | 103.255 | 19.448 | CaF2 |  |
| 29 | sphere | -1048.656 | 33.74 | air |  |
| 30 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.093313E-08 | 4.522834E-12 | -2.018073E-16 | 2.267148E-20 | -3.670991E-24 | 2.228767E-28 |
| 3 | 0 | 6.511812E-08 | -3.723599E-12 | 1.013032E-16 | -2.501488E-21 | 1.383272E-24 | -1.154892E-28 |
| 5 | 0 | 2.476497E-08 | -5.194074E-12 | 2.934576E-14 | -6.771024E-18 | 4.483389E-21 | -9.723939E-25 |
| 7 | -0.08634921 | 5.766118E-08 | 1.400403E-11 | 1.171617E-14 | -2.406379E-18 | 8.068244E-22 | -6.319119E-26 |
| 9 | 0 | 2.476497E-08 | -5.194074E-12 | 2.934576E-14 | -6.771024E-18 | 4.483389E-21 | -9.723939E-25 |
| 10 | 3.403605 | -2.532676E-09 | 4.911669E-14 | 1.807856E-18 | -2.255506E-22 | 1.792109E-26 | -6.21803E-31 |
| 13 | -0.5700272 | 1.734919E-10 | 1.781213E-15 | -7.464135E-21 | 1.125815E-24 | -3.288087E-29 | 4.085249E-34 |
| 14 | 0 | 6.268611E-09 | 9.79024E-13 | 5.096073E-17 | -4.749646E-20 | 1.007847E-23 | 2.645246E-29 |
| 16 | -0.9969546 | 4.762518E-09 | 8.200176E-13 | 6.576997E-18 | -5.959712E-20 | 1.769682E-23 | -1.119411E-27 |
| 18 | 0 | 6.268611E-09 | 9.79024E-13 | 5.096073E-17 | -4.749646E-20 | 1.007847E-23 | 2.645246E-29 |
| 21 | 0 | 7.500151E-08 | -2.370496E-11 | -1.96533E-15 | 3.91395E-19 | -1.267664E-23 | -8.319497E-28 |
| 23 | 0 | -5.983025E-09 | 2.38334E-11 | -4.396313E-16 | -2.197526E-19 | 1.954211E-23 | -3.173836E-29 |
| 24 | 0 | 4.080007E-08 | -9.297261E-12 | 1.873727E-15 | -1.41832E-19 | 1.17105E-23 | -3.681475E-28 |
| 26 | 0 | -3.78304E-07 | -1.883182E-12 | -8.030466E-16 | -7.057718E-19 | 8.165762E-23 | 1.411746E-26 |
| 28 | 0 | -9.452418E-08 | -1.957493E-11 | -1.244651E-14 | 0 | -2.398432E-22 | -4.378158E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance behind the stop is negative: the stop lies inside the first lens behind it, as
  printed.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 7.7 to 14 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
