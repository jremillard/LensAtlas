# Miniature camera lens, 6 elements, 4.149 mm, f/2

- lens: US10613294B2/embodiment-1
- source: US10613294B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.149
- f_number: 2
- half_field_deg: 40.245
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.149 mm at f/2, with a half field of
40.245 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.307 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.245 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.844 | 0.46 | 1.6963 / 56.3 | element 1, asphere |
| 2 | 2.905 | 0.282 | air | asphere |
| 3 | 4.721 | 0.385 | 1.514 / 56.8 | element 2, asphere |
| 4 | 10.799 | 0.205 | air | asphere |
| 5 | -1510.801 | 0.292 | 1.6659 / 20.5 | element 3, asphere |
| 6 | -1481.96 | 0.2 | air | asphere |
| 7 | -3.108 | 0.635 | 1.7057 / 52.15 | element 4, asphere |
| 8 | -1.582 | 0.077 | air | asphere |
| 9 | -1.447 | 0.272 | 1.7009 / 25.6 | element 5, asphere |
| 10 | -3.736 | 0.266 | air | asphere |
| 11 | 1.65 | 1.003 | 1.527 / 32 | element 6, asphere |
| 12 | 1.64 | 0.614 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.58085 | -0.006613691 | 0.007615205 | -0.012099143 | 0.014402326 | -0.010108995 | 0.002943087 | -2.51992E-04 |
| 2 | 1.3664 | -0.001170228 | -0.002240348 | 0.002389474 | -8.82456E-04 | -0.007375485 | 0.007722114 | -0.00454768 |
| 3 | -51.623 | 0.011702661 | -0.050505776 | -0.002665559 | 0.035316638 | -0.064882471 | 0.031784917 | -0.003944929 |
| 4 | -21.48 | -0.065467748 | -0.036230764 | -0.03350369 | 0.055575933 | -0.059273757 | 0.026874681 | -0.001262825 |
| 5 | -1.1284E+13 | -0.077938732 | -0.042472434 | -0.044052023 | -0.00432379 | 0.022466932 | 7.51206E-04 | -0.002698119 |
| 6 | -4.4613E+07 | -0.037834807 | 0.053785748 | -0.14010488 | 0.14630473 | -0.088050003 | 0.020039873 | 0.001996655 |
| 7 | 4.429 | -0.021313454 | 0.027704776 | 0.062841922 | -0.058852298 | -0.010390531 | 0.023403554 | -0.004221348 |
| 8 | -0.28144 | 0.011442318 | -0.035222004 | 0.05377326 | -0.037904352 | 0.015822308 | -0.002829882 | 3.05439E-04 |
| 9 | -4.1784 | -0.002234494 | -0.18481285 | 0.37005569 | -0.4362125 | 0.30337847 | -0.11072783 | 0.016039287 |
| 10 | -1.1821 | -0.1614758 | 0.24403475 | -0.25558075 | 0.17076962 | -0.064002235 | 0.0123 | -9.55E-04 |
| 11 | -11.012 | -0.1614758 | 0.030919637 | -0.001952991 | -2.61477E-04 | 9.49E-06 | 6.65E-06 | -5.78E-07 |
| 12 | -4.064 | -0.11505466 | 0.01654066 | -0.00291448 | 3.02428E-04 | -1.68E-05 | 4.58E-07 | -7.81E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.149 | mm | 0.0166 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11 (-0.1614758),
  so one of the two was probably copied by mistake. With the printed numbers rays off the axis do
  not meet in a sharp point. The other lenses of this applicant from the same time have the same
  fault. The number is as printed.
