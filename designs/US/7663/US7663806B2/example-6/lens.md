# Projection lens, 14 elements, focal length 1

- lens: US7663806B2/example-6
- source: US7663806B2
- example: Table 6 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1
- half_field_deg: 59.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 14 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 59.7 degrees.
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

| position | focal length | object distance | half field (deg) | d6 | d9 | d27 |
|---|---|---|---|---|---|---|
| 1 | 1 | 51.923 | 59.7 | 1.889 | 3.984 | 0.01074368 |
| 2 | 1 | 77.885 | 59.7 | 2.065 | 3.808 | 0.01088116 |
| 3 | 1 | 121.154 | 59.7 | 2.193 | 3.68 | 0.0111166 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.363 | 1.108 | 1.491 / 57.6 | element 1, asphere |
| 2 | 36.144 | 2.147 | air | asphere |
| 3 | 7.325 | 0.45 | 1.773 / 49.6 | element 2 |
| 4 | 3.707 | 1.332 | air |  |
| 5 | 11.404 | 0.346 | 1.847 / 23.8 | element 3 |
| 6 | 2.762 | d6 | air |  |
| 7 | -5.529 | 0.26 | 1.623 / 58.2 | element 4 |
| 8 | 4.736 | 0.94 | 1.673 / 32.1 | element 5 |
| 9 | -9.418 | d9 | air |  |
| 10 | 20.499 | 0.643 | 1.581 / 40.7 | element 6 |
| 11 | -14.07 | 0.519 | air |  |
| 12 | infinity | 2.14 | air | stop |
| 13 | 3.573 | 0.963 | 1.728 / 28.5 | element 7 |
| 14 | -3.165 | 0.173 | 1.804 / 46.6 | element 8 |
| 15 | 2.23 | 1.27 | 1.497 / 81.6 | element 9 |
| 16 | -3.938 | 0.052 | air |  |
| 17 | -5.652 | 0.467 | 1.51 / 56.2 | element 10, asphere |
| 18 | -7.174 | 0.052 | air | asphere |
| 19 | -130.959 | 1.031 | 1.487 / 70.2 | element 11 |
| 20 | -2.799 | 0.173 | 1.847 / 23.8 | element 12 |
| 21 | 6.308 | 1.425 | 1.497 / 81.6 | element 13 |
| 22 | -3.147 | 0.052 | air |  |
| 23 | 9.885 | 0.973 | 1.497 / 81.6 | element 14 |
| 24 | -7.742 | 1.149 | air |  |
| 25 | infinity | 4.015 | 1.639 / 55.4 | glass block or cover glass |
| 26 | infinity | 0.19 | 1.487 / 70.2 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 1.635E-02 | 8.594E-04 | -3.438E-04 | -1.734E-05 | 1.141E-05 | -7.518E-07 | -5.515E-08 | 5.611E-09 | 4.969E-10 | -5.53E-11 |
| 2 | -3.798 | 1.828E-02 | 3.71E-04 | -3.349E-04 | 3.104E-06 | -1.08E-06 | -3.261E-07 | 7.753E-08 | 5.911E-09 | -3.111E-10 | -6.66E-11 |
| 17 | 0 | 0 | 1.18E-02 | -1.247E-02 | 9.643E-04 | 8.025E-03 | -4.912E-03 | 4.23E-04 | 2.589E-04 | 0 | 0 |
| 18 | 0 | 0 | 1.852E-02 | -2.109E-02 | 1.679E-02 | -8.709E-03 | 3.963E-03 | -1.641E-03 | 2.897E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 1.80 to 2.40.
- The positions are the projection distances of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
