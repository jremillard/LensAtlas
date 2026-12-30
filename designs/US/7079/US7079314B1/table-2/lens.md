# Lithography lens for 193 nm with two mirrors, 6 times smaller, NA 0.75

- lens: US7079314B1/table-2
- source: US7079314B1
- example: Second embodiment, Table 2, FIG. 4, in text.md
- type: lithography, mirrors and lenses
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.16667
- numerical_aperture: 0.75
- wavelength_um: 0.1933
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon. All parts stand on one straight axis, which makes it
easier to build than a folded one. Two mirrors in the first part keep the colors together and the
image flat; the lenses behind them make the small image. The lenses are of quartz glass, and one of
calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.5603261 and CaF2 1.5014548.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 49.9981 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Numerical aperture at the object 0.125.
- Field: not given in the text.
- Image: surface 31, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 521.54601 | 23 | SiO2 |  |
| 2 | sphere | -191794.5079 | 0.944905 | air |  |
| 3 | even asphere | 194.28987 | 30 | SiO2 |  |
| 4 | sphere | 452.66236 | 300 | air |  |
| 5 | sphere | -589.38426 | 12 | SiO2 |  |
| 6 | sphere | 1106.79674 | 5 | air |  |
| 7 | even asphere | -482.64964 | -5 | mirror | concave mirror |
| 8 | sphere | 1106.79671 | -12 | SiO2 |  |
| 9 | sphere | -589.38426 | -273.707398 | air |  |
| 10 | even asphere | 455.39924 | 477.535323 | mirror | concave mirror |
| 11 | sphere | 300.69546 | 29 | SiO2 |  |
| 12 | sphere | -3836.44237 | 191.527911 | air |  |
| 13 | even asphere | -4996.75666 | 15 | SiO2 |  |
| 14 | sphere | 1631.22452 | 164.229823 | air |  |
| 15 | sphere | 761.4397 | 32 | SiO2 |  |
| 16 | sphere | -416.24467 | 7.787594 | air |  |
| 17 | even asphere | 385.9021 | 43.19865 | CaF2 |  |
| 18 | sphere | -325.55463 | 16.575364 | air |  |
| 19 | sphere | -220.30976 | 20 | SiO2 |  |
| 20 | sphere | -755.61144 | 9.063759 | air |  |
| 21 | sphere | 359.10784 | 37.871908 | SiO2 |  |
| 22 | sphere | -1575.91947 | 1.46456 | air |  |
| 23 | sphere | 235.63612 | 32 | SiO2 |  |
| 24 | even asphere | -2200.62013 | 1 | air |  |
| 25 | sphere | 159.8957 | 33.6 | SiO2 |  |
| 26 | sphere | 2158.79385 | 0 | air |  |
| 27 | sphere | 406.09986 | 9.5 | SiO2 |  |
| 28 | sphere | 68.76384 | 4.196119 | air |  |
| 29 | sphere | 70.58705 | 75.473363 | SiO2 |  |
| 30 | sphere | 2340.17874 | 8 | air |  |
| 31 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.5603261; CaF2 is calcium fluoride with the index 1.5014548. A
mirror sends the light back into the material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.55326E-09 | -1.40791E-13 | 1.76234E-18 | -1.55625E-22 | 0 |
| 7 | 7.430564 | 1.99E-09 | -9.57889E-13 | -1.22172E-16 | 3.05937E-20 | -1.26279E-23 |
| 10 | 0 | 4.34199E-10 | 3.27908E-15 | 3.60429E-20 | -6.22589E-25 | 0 |
| 13 | 0 | -6.01871E-08 | -1.11865E-12 | -1.77478E-17 | 1.04425E-24 | -2.36872E-26 |
| 17 | 0 | -1.27289E-08 | 1.12712E-13 | -2.3772E-19 | 2.83035E-22 | -1.77785E-26 |
| 24 | 0 | 1.98616E-08 | -1.09623E-13 | 1.06669E-17 | -4.66071E-22 | 8.53932E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.16667 |  | 0.000667 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 8 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it in the second part of the lens, near the pupil, and says that the image
  side is telecentric. With the stop at surface 15 the middle rays reach the image nearly straight,
  so that is the best guess.
- The distance from the mask to the first lens is not printed, and the last distance of the table,
  9.37957 mm, is not where the image lies. With 8 mm behind the last lens and the length of 1339.26
  mm that the patent uses for its condition (1), image, reduction and the printed magnification of
  the first part (0.6135) all follow.
- The lens has two images: one between the two parts and one on the wafer. The mirrors have no hole
  in the table; the light passes them beside the axis or through an opening.
- Correction: for surface 24 the constant D is printed as -0.466071 x 10^-2, which is a cut
  exponent. With 10^-21 the image is right.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
