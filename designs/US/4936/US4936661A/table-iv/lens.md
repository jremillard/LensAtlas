# Zoom lens, 8 elements, 29 to 77.8 mm, f/2.9 to 5.7

- lens: US4936661A/table-iv
- source: US4936661A
- example: Table IV in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77.8
- f_number: 2.9 to 5.7
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Opcon Associates, Inc. from the patent "Zoom lens with short back focal length". It
has 8 elements and 3 aspheric surfaces. The focal length is 29 to 77.8 mm at f/2.9 to 5.7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d7 | d14 |
|---|---|---|---|---|
| 1 | 29 | 2.9 | 9.48 | 4.4 |
| 2 | 49.97 | not given | 4.48 | 21.21 |
| 3 | 77.8 | 5.7 | 2 | 43.81 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.202 | 5.18 | 1.7762 / 49.4 | element 1 |
| 2 | -48.885 | 0.1 | air |  |
| 3 | 15.667 | 4.4 | 1.5343 / 48.6 | element 2 |
| 4 | -42.958 | 0.16 | air | asphere |
| 5 | 108.68 | 1 | 1.8127 / 25.3 | element 3 |
| 6 | 23.623 | 4.96 | 1.4891 / 70.2 | element 4 |
| 7 | -16.06 | d7 | air | asphere |
| 8 | -425.2 | 4.04 | 1.4891 / 70.2 | element 5, asphere |
| 9 | -35.43 | 1.35 | air |  |
| 10 | -14.147 | 1 | 1.7162 / 53.7 | element 6 |
| 11 | -251.46 | 2.8 | 1.7617 / 27.3 | element 7 |
| 12 | -22.503 | 3 | air |  |
| 13 | -10.583 | 1.22 | 1.7762 / 49.4 | element 8 |
| 14 | -44.445 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 1.0386E-04 | 1.4209E-07 | -8.8495E-09 | 1.2477E-10 | -1.0367E-12 | 3.6556E-15 |
| 7 | 0 | 4.2721E-05 | 1.2484E-07 | 9.7079E-09 | -1.8444E-10 | 1.8644E-12 | -7.7975E-15 |
| 8 | 0 | 1.1339E-04 | 4.8165E-07 | 1.8776E-08 | -5.7571E-10 | 8.9994E-12 | -4.6768E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Table IV in text.md |
| f_2 | focal length | position 2 | 49.97 | mm | 0.2 | printed | Table IV in text.md |
| f_3 | focal length | position 3 | 77.8 | mm | 0.311 | printed | Table IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent says that this lens is scaled for a picture diagonal of 43.2 mm; half of that is
  used.
- The patent gives refractive indices and Abbe numbers for the e line (546.1 nm).
- The lenses are scaled for a picture diagonal of 43.2 mm.
- D to I are taken as the terms of 4th to 14th order of the asphere, without a conic constant.
- The printed image distance is the place of best focus. It is up to 0.22 mm away from the paraxial
  focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
