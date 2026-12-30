# Miniature camera lens, 6 elements, 4.122 mm, f/2

- lens: US10578835B2/embodiment-1
- source: US10578835B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.122
- f_number: 2
- half_field_deg: 40.435
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.122 mm at f/2, with a half field of
40.435 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.286 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.435 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.853 | 0.417 | 1.661 / 56.3 | element 1, asphere |
| 2 | 2.395 | 0.254 | air | asphere |
| 3 | 3.914 | 0.598 | 1.7378 / 56.8 | element 2, asphere |
| 4 | 9.734 | 0.27 | air | asphere |
| 5 | -1440.387 | 0.246 | 1.7099 / 21 | element 3, asphere |
| 6 | -1440.489 | 0.212 | air | asphere |
| 7 | -2.959 | 0.542 | 1.53 / 56.25 | element 4, asphere |
| 8 | -1.465 | 0.047 | air | asphere |
| 9 | -1.476 | 0.25 | 1.614 / 25.6 | element 5, asphere |
| 10 | -4.942 | 0.192 | air | asphere |
| 11 | 1.503 | 0.988 | 1.5893 / 38.4 | element 6, asphere |
| 12 | 1.655 | 0.647 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.47931 | -0.013624871 | 0.009163715 | -0.014684706 | 0.012702369 | -0.008721947 | 0.003614374 | -8.73236E-04 |
| 2 | 0.92131 | -0.014108599 | -0.004171618 | 0.004660818 | -0.001921062 | -0.011941123 | 0.007758041 | -0.001496493 |
| 3 | -22.472 | 0.02070282 | -0.03629249 | -0.001645111 | 0.039107616 | -0.066677019 | 0.032512073 | -0.003682533 |
| 4 | -2.8831 | -0.045969295 | -0.023102335 | -0.035831812 | 0.060378762 | -0.064381502 | 0.027746972 | -0.002192747 |
| 5 | -9.2203E+18 | -0.086569147 | -0.044426019 | -0.053211617 | -0.004897178 | 0.027083864 | 0.003294818 | -0.002710649 |
| 6 | -6.8637E+11 | -0.047154364 | 0.044610284 | -0.14172308 | 0.15161548 | -0.087969063 | 0.02136664 | 7.76678E-05 |
| 7 | 3.5124 | -0.036044622 | 0.047771027 | 0.06904833 | -0.057064473 | -0.012803119 | 0.020719675 | -0.003852066 |
| 8 | -0.30345 | 0.003141756 | -0.036625606 | 0.063406055 | -0.036375332 | 0.0182365 | -0.003021527 | -1.17534E-04 |
| 9 | -8.1006 | 0.002528892 | -0.18562886 | 0.36258052 | -0.430617 | 0.30134518 | -0.11140829 | 0.016572903 |
| 10 | -9.2573 | -0.15995424 | 0.24099831 | -0.25745302 | 0.17114676 | -0.063898156 | 0.0124 | -9.73E-04 |
| 11 | -10.102 | -0.15995424 | 0.029457444 | -0.002191334 | -2.14709E-04 | 1.02E-05 | 6.83E-06 | -6.53E-07 |
| 12 | -4.2896 | -0.10563226 | 0.016624113 | -0.00293573 | 3.05894E-04 | -1.69E-05 | 4.85E-07 | -1.24E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.122 | mm | 0.0165 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15995424), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
