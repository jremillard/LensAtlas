# Projection zoom lens 13 to 19.6 mm, embodiment 17

- lens: US10488636B2/embodiment-17
- source: US10488636B2
- example: Tables 65 to 67 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens in five groups for a digital mirror projector, 14 elements. By Ricoh Company, Ltd., from
the patent "Projection zoom lens and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1600 from surface 1.
- Stop: surface 20.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: image heights up to 11.7.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | d6 | d13 | d15 | d20 | d27 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 13 | 7.78 | 11.26 | 14.58 | 1.15 | 32.048 | -0.0004 |
| 2 | 15.9705 | 10.25 | 4.03 | 12.74 | 1.6 | 38.155 | -0.0004 |
| 3 | 19.6 | 10.79 | 1.24 | 8.15 | 1.97 | 44.569 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.24 | 2 | 1.834 / 37.3 | element 1 |
| 2 | 27.089 | 6.82 | air |  |
| 3 | -28.909 | 4.11 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -41.619 | 5.15 | air | asphere |
| 5 | 232.358 | 2 | 1.84666 / 23.8 | element 3 |
| 6 | 31.359 | d6 | air |  |
| 7 | 100.871 | 6.31 | 1.74077 / 27.8 | element 4 |
| 8 | -41.788 | 0.3 | air |  |
| 9 | -67.854 | 1.5 | 1.497 / 81.5 | element 5 |
| 10 | 24.445 | 6.08 | air |  |
| 11 | -306.482 | 6.2 | 1.64769 / 33.8 | element 6 |
| 12 | -19.724 | 1.5 | 1.7725 / 49.6 | cemented, element 7 |
| 13 | 900.463 | d13 | air |  |
| 14 | 54.428 | 5.1 | 1.72 / 46 | element 8 |
| 15 | 194.638 | d15 | air |  |
| 16 | 27.383 | 4.15 | 1.6935 / 53.2 | element 9 |
| 17 | 143.103 | 6.34 | air |  |
| 18 | 17.843 | 4.45 | 1.497 / 81.5 | element 10 |
| 19 | -2202.465 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 562.52 | 1.3 | 1.834 / 37.3 | element 11 |
| 22 | 10.645 | 4.83 | 1.48749 / 70.4 | cemented, element 12 |
| 23 | -206.486 | 2.56 | air |  |
| 24 | -15.873 | 1.6 | 1.816 / 46.6 | element 13 |
| 25 | -31.921 | 0.3 | air |  |
| 26 | 80.506 | 4.34 | 1.497 / 81.6 | element 14, asphere |
| 27 | -17.9 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.2 | plane plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.089E-04 | -2.1545E-07 | 3.4221E-10 | -5.1419E-14 | -6.0438E-16 | 1.0157E-18 | -4.7724E-22 |
| 4 | 0 | 9.763E-05 | -8.6404E-08 | -1.6528E-10 | 7.2022E-13 | 1.4422E-15 | -5.5255E-18 | 4.29E-21 |
| 26 | 0 | -1.3573E-05 | 9.3515E-08 | 0 | 0 | 0 | 0 | 0 |
| 27 | -0.0233 | 1.4683E-05 | 7.3409E-08 | -2.9796E-10 | 1.0532E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | Tables 65 to 67 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.078 | printed | Tables 65 to 67 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The headline of table 65 (14.2 to 21.1 mm, 39.6 degrees) is copied from the lens before. The lens
  has 13.0 to 19.6 mm, as most others of the patent.
- The thickness of the cover glass is not printed for this lens; 1 mm is taken, as in the others.
- F-number 2.55 at the short end, 3.34 at the long end.
- The plane surface 20 in the table is taken as the stop. The text does not say so, but the printed
  distance of the pupil from the display (condition 11, about 4.3 times the picture height) leads
  there.
- The space in front of the cover glass is not printed (called Bf). It is calculated for the screen
  at 1600 mm, the distance of the examples.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
