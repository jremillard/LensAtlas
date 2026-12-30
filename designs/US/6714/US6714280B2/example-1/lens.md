# Lithography lens of two fluoride crystals for 157 nm, 4 times smaller, NA 0.845

- lens: US6714280B2/example-1
- source: US6714280B2
- example: Working example 1, Table 1, FIG. 1, in text.md
- type: lithography, lenses
- elements: 23
- surfaces: sphere, even asphere
- materials: calcium fluoride, barium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.845
- wavelength_um: 0.15762
- reading: AI

## Description

A reducing lens for making chips, by Nikon. It has 23 lenses and no mirror. 4 of them are of barium
fluoride and the others of calcium fluoride. The two crystals together correct the color error, so
the laser may have a wider spectrum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 157.62 nm, the wavelength of the patent: CaF2 1.5593067 and BaF2 1.65669.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 47.6439 from surface 1.
- Stop: surface 33.
- Numerical aperture at the object 0.21125.
- Field: image heights up to 11.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2380.0509 | 13.6278 | CaF2 |  |
| 2 | 171.7478261019 | 26.7024 | air | asphere |
| 3 | -110 | 13.1129 | CaF2 |  |
| 4 | 4921.0571 | 11.7166 | air |  |
| 5 | -272.6690207092 | 60 | CaF2 | asphere |
| 6 | -180.1654 | 1 | air |  |
| 7 | 2763.881 | 40.2373 | CaF2 |  |
| 8 | -305.5742 | 1 | air |  |
| 9 | 365.9755 | 50 | CaF2 |  |
| 10 | -5893.0378 | 10 | air |  |
| 11 | 260 | 36.2143 | CaF2 |  |
| 12 | 634.6682 | 59.6148 | air |  |
| 13 | 230.701 | 37.337 | CaF2 |  |
| 14 | 962.5981 | 1 | air |  |
| 15 | 152.7062603458 | 41.7394 | CaF2 | asphere |
| 16 | 1417.9856 | 1.9957 | air |  |
| 17 | 1636.2819 | 40.4438 | BaF2 |  |
| 18 | 104.2342 | 34.363 | air |  |
| 19 | -169.9137178141 | 13 | BaF2 | asphere |
| 20 | 283.6735 | 95.9901 | air |  |
| 21 | -115.5481 | 42 | BaF2 |  |
| 22 | -5134.116 | 1 | air |  |
| 23 | 2326.7317 | 50 | CaF2 |  |
| 24 | -135.1195 | 1 | air |  |
| 25 | -148.1207 | 18 | BaF2 |  |
| 26 | 1305.4319021448 | 1 | air | asphere |
| 27 | 486.165 | 48.9796 | CaF2 |  |
| 28 | -290.6419 | 1 | air |  |
| 29 | -1918.5756494379 | 25.8916 | CaF2 | asphere |
| 30 | -340.4681 | 4.205 | air |  |
| 31 | 623.2663 | 38.9621 | CaF2 |  |
| 32 | -625.1668 | 6.6653 | air |  |
| 33 | infinity | 37.7977 | air | stop |
| 34 | 632.195 | 50.8672 | CaF2 |  |
| 35 | -336.2637 | 13.0123 | air |  |
| 36 | -240.4745 | 28 | CaF2 |  |
| 37 | -411.3026 | 1 | air |  |
| 38 | 2382.1181 | 45.7518 | CaF2 |  |
| 39 | -569.5006 | 1 | air |  |
| 40 | 491.6154 | 30.235 | CaF2 |  |
| 41 | infinity | 1 | air |  |
| 42 | 141.6068 | 40.8667 | CaF2 |  |
| 43 | 372.2287569048 | 1 | air | asphere |
| 44 | 204.714 | 35.0066 | CaF2 |  |
| 45 | 736.2331 | 3.992 | air |  |
| 46 | 105724.5915 | 49.2429 | CaF2 |  |
| 47 | 5041.4655 | 9.5687 | air |  |

CaF2 is calcium fluoride with the index 1.5593067; BaF2 is barium fluoride with the index 1.65669.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.25213E-07 | 8.54919E-12 | -3.82324E-16 | -3.15101E-20 | 1.60874E-23 | -1.69016E-27 |
| 5 | 0 | 2.68956E-08 | -3.37112E-13 | 1.78167E-17 | -4.58342E-22 | 3.21583E-25 | 9.53761E-30 |
| 15 | 0 | -2.51687E-08 | -1.08919E-12 | -5.61817E-17 | -2.72147E-21 | -5.27629E-26 | -8.03358E-30 |
| 19 | 0 | 3.89418E-08 | 5.78717E-12 | 2.26212E-18 | 1.31053E-20 | -2.44777E-24 | 3.2475E-28 |
| 26 | 0 | 3.00381E-08 | -1.0962E-13 | -1.75786E-17 | 5.50364E-22 | -2.07928E-27 | 1.60157E-31 |
| 29 | 0 | -2.43407E-08 | 5.96396E-14 | -8.33925E-18 | 1.08673E-22 | -7.9853E-27 | 2.37943E-31 |
| 43 | 0 | -4.48251E-08 | 2.92295E-12 | -5.41906E-17 | -6.50095E-21 | 6.54955E-25 | -2.00191E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.845 |  | 0.0084 | printed | text |
| image | paraxial image behind the last surface of the table |  | 9.5687 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.845 at the image is printed. The one at the object is this
  times the magnification.
- Field: half the printed image diameter of 22.6 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
