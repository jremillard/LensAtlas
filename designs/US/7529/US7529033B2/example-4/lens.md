# Projection lens, 16 elements, focal length 1

- lens: US7529033B2/example-4
- source: US7529033B2
- example: Table 4 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1
- half_field_deg: 56.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 16 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 56.1 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | half field (deg) | d2 | d10 | d29 |
|---|---|---|---|---|---|---|
| 1 | 1 | 81 | 56.1 | 0.6372 | 15.8933 | 0.0001471677 |
| 2 | 1 | 89.8 | 56.1 | 0.6113 | 15.8865 | 2.58205e-05 |
| 3 | 1 | 98.6 | 56.1 | 0.5855 | 15.8796 | 9.08801e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.2467 | 1.1882 | 1.491 / 57.6 | element 1, asphere |
| 2 | 141.6726 | d2 | air | asphere |
| 3 | 13.3658 | 0.5941 | 1.6968 / 55.5 | element 2 |
| 4 | 6.395 | 2.7811 | air |  |
| 5 | 90.827 | 0.465 | 1.6968 / 55.5 | element 3 |
| 6 | 5.9406 | 2.1491 | air |  |
| 7 | -22.4712 | 0.3737 | 1.60311 / 60.6 | element 4 |
| 8 | 5.973 | 3.377 | 1.68893 / 31.1 | element 5 |
| 9 | -5.973 | 0.3272 | 1.80518 / 25.4 | element 6 |
| 10 | 54.8422 | d10 | air |  |
| 11 | 22.0405 | 0.7026 | 1.80518 / 25.4 | element 7 |
| 12 | -49.0666 | 2.7553 | air |  |
| 13 | infinity | 2.4712 | air | stop |
| 14 | -5.6913 | 0.2067 | 1.7725 / 49.6 | element 8 |
| 15 | -24.3374 | 0.0344 | air |  |
| 16 | 4.44 | 1.4999 | 1.64769 / 33.8 | element 9 |
| 17 | -3.2502 | 0.2067 | 1.804 / 46.6 | element 10 |
| 18 | 3.7214 | 1.6566 | 1.497 / 81.6 | element 11 |
| 19 | -3.7214 | 0.0517 | air |  |
| 20 | -5.7402 | 0.5338 | 1.51007 / 56.2 | element 12, asphere |
| 21 | -12.9074 | 0.0517 | air | asphere |
| 22 | 10.6987 | 1.5636 | 1.497 / 81.6 | element 13 |
| 23 | -2.87 | 0.2239 | 1.79952 / 42.2 | element 14 |
| 24 | 4.757 | 1.5206 | 1.48749 / 70.2 | element 15 |
| 25 | -7.3306 | 0.0517 | air |  |
| 26 | 10.7312 | 1.679 | 1.497 / 81.6 | element 16 |
| 27 | -4.9797 | 3.8025 | air |  |
| 28 | infinity | 6.9399 | 1.5168 / 64.2 | glass block or cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 5.9921E-03 | 1.1963E-03 | 2.9393E-05 | -9.7056E-05 | 1.7693E-05 | -9.6955E-07 | -5.3643E-08 | 8.9497E-09 | -3.8363E-10 | 6.1374E-12 |
| 2 | -3.7978 | 5.5227E-03 | 1.2885E-03 | -3.7677E-04 | 3.7826E-05 | 1.1406E-07 | -9.6844E-07 | 1.0403E-07 | 5.7356E-09 | -1.3013E-09 | 4.8531E-11 |
| 20 | 0 | 0 | 1.2745E-02 | -6.8868E-03 | 3.2482E-03 | 5.7189E-04 | -1.3761E-03 | 4.9591E-04 | -4.6582E-05 | 0 | 0 |
| 21 | 0 | 0 | 1.3359E-02 | -9.146E-03 | 7.7602E-03 | -3.6157E-03 | 6.1874E-04 | 4.0942E-05 | -1.5675E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- The positions are the projection distances of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
