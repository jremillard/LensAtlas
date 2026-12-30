# Projection lens, 16 elements, focal length 1

- lens: US7663806B2/example-3
- source: US7663806B2
- example: Table 3 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1
- half_field_deg: 59.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 16 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 59.6 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | half field (deg) | d4 | d8 | d11 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 102.183 | 59.6 | 1.605 | 2.895 | 1.344 | 0.003210216 |
| 2 | 1 | 154.603 | 59.6 | 1.56 | 2.814 | 1.469 | 0.003371564 |
| 3 | 1 | 190.202 | 59.6 | 1.539 | 2.777 | 1.527 | 0.003364456 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.047 | 1.083 | 1.491 / 57.6 | element 1, asphere |
| 2 | 641.847 | 1.423 | air | asphere |
| 3 | 8.887 | 0.464 | 1.713 / 53.9 | element 2 |
| 4 | 4.891 | d4 | air |  |
| 5 | 7.166 | 0.464 | 1.773 / 49.6 | element 3 |
| 6 | 3.125 | 1.361 | air |  |
| 7 | -63.758 | 0.387 | 1.805 / 25.4 | element 4 |
| 8 | 3.869 | d8 | air |  |
| 9 | 16.355 | 0.928 | 1.773 / 49.6 | element 5 |
| 10 | 3.086 | 1.418 | 1.699 / 30.1 | element 6 |
| 11 | -42.559 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 5.076 | 1.841 | 1.847 / 23.8 | element 7 |
| 14 | -18.252 | 0.117 | air |  |
| 15 | -10.46 | 0.232 | 1.834 / 37.2 | element 8 |
| 16 | 2.302 | 0.968 | 1.532 / 48.8 | element 9 |
| 17 | -30.605 | 0.046 | air |  |
| 18 | 5.327 | 0.963 | 1.487 / 70.4 | element 10 |
| 19 | -5.017 | 0.131 | air |  |
| 20 | -5.52 | 0.464 | 1.51 / 56.2 | element 11, asphere |
| 21 | -7.287 | 0.046 | air | asphere |
| 22 | 58.095 | 0.186 | 1.773 / 49.6 | element 12 |
| 23 | 3.734 | 1.226 | 1.497 / 81.6 | element 13 |
| 24 | -6.688 | 0.046 | air |  |
| 25 | -16.561 | 0.186 | 1.805 / 25.4 | element 14 |
| 26 | 3.996 | 1.352 | 1.497 / 81.6 | element 15 |
| 27 | -5.937 | 0.046 | air |  |
| 28 | 6.761 | 1.295 | 1.497 / 81.6 | element 16 |
| 29 | -6.035 | 1.417 | air |  |
| 30 | infinity | 3.866 | 1.517 / 64.2 | glass block or cover glass |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 6.212E-03 | 3.883E-03 | -7.525E-04 | 3.966E-06 | 1.208E-05 | -7.96E-07 | -6.206E-08 | 4.472E-09 | 5.446E-10 | -4.192E-11 |
| 2 | -3.798 | 6.261E-03 | 2.704E-03 | -5.091E-04 | 8.604E-06 | 1.364E-06 | -2.474E-07 | 5.023E-08 | 9.743E-10 | -6.726E-10 | 3.039E-11 |
| 20 | 0 | 0 | -5.251E-04 | 7.775E-03 | -1.521E-03 | -3.188E-03 | 3.687E-03 | -1.843E-03 | 3.962E-04 | 0 | 0 |
| 21 | 0 | 0 | 8.36E-04 | 1.104E-02 | -7.711E-03 | 9.036E-04 | 2.775E-03 | -2.112E-03 | 4.905E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 1.80 to 2.40.
- The positions are the projection distances of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
