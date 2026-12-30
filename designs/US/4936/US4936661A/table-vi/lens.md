# Zoom lens, 9 elements, 29.6 to 160.3 mm, f/4.2 to 8.6

- lens: US4936661A/table-vi
- source: US4936661A
- example: Table VI in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29.6 to 160.3
- f_number: 4.2 to 8.6
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Opcon Associates, Inc. from the patent "Zoom lens with short back focal length". It
has 9 elements and 2 aspheric surfaces. The focal length is 29.6 to 160.3 mm at f/4.2 to 8.6. The
table gives 4 positions.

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

| position | focal length | F-number | d3 | d8 | d15 |
|---|---|---|---|---|---|
| 1 | 29.6 | 4.2 | 13.32 | 11.73 | 6 |
| 2 | 50 | not given | 9.76 | 6.57 | 21.4 |
| 3 | 85 | not given | 5.09 | 4.26 | 43.6 |
| 4 | 160.3 | 8.6 | 0.5 | 3.12 | 87.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.134 | 1.2 | 1.7762 / 49.4 | element 1 |
| 2 | 79.196 | 2.53 | 1.7343 / 28.1 | element 2 |
| 3 | -100.279 | d3 | air |  |
| 4 | 19.591 | 3.98 | 1.5914 / 61 | element 3 |
| 5 | 6681.9 | 0.1 | air | asphere |
| 6 | 59.267 | 1.3 | 1.8127 / 25.3 | element 4 |
| 7 | 22.155 | 6.48 | 1.4891 / 70.2 | element 5 |
| 8 | -23.391 | d8 | air |  |
| 9 | 81.648 | 5.81 | 1.5187 / 64 | element 6, asphere |
| 10 | -37 | 0.82 | air |  |
| 11 | -19.642 | 1 | 1.8396 / 42.8 | element 7 |
| 12 | 84.909 | 3.37 | 1.7471 / 27.6 | element 8 |
| 13 | -20.148 | 2.55 | air |  |
| 14 | -10.873 | 1.02 | 1.7762 / 49.4 | element 9 |
| 15 | -102.707 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | 4.8178E-05 | 5.0097E-08 | 1.3449E-10 | 2.9182E-12 | -3.5994E-14 | 1.2406E-16 |
| 9 | 0 | 6.7164E-05 | 1.7562E-07 | 4.9909E-09 | -3.6481E-11 | 1.7331E-13 | 2.2697E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.6 | mm | 0.118 | printed | Table VI in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table VI in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | Table VI in text.md |
| f_4 | focal length | position 4 | 160.3 | mm | 0.641 | printed | Table VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent says that this lens is scaled for a picture diagonal of 43.2 mm; half of that is
  used.
- The patent gives refractive indices and Abbe numbers for the e line (546.1 nm).
- The lenses are scaled for a picture diagonal of 43.2 mm.
- D to I are taken as the terms of 4th to 14th order of the asphere, without a conic constant.
- The printed image distance is the place of best focus. It is up to 0.36 mm away from the paraxial
  focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
