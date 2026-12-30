# Wide-angle lens, 13 elements, 20.442 mm, f/2.8

- lens: US4957355A/embodiment-1
- source: US4957355A
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.442
- f_number: 2.8
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 13 elements
and one aspheric surface. The focal length is 20.442 mm at f/2.8, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.995 | 5 | 1.5186 / 70.08 | element 1 |
| 2 | 95.859 | 0.1 | air |  |
| 3 | 23.281 | 1.4 | 1.80458 / 25.49 | element 2 |
| 4 | 10.195 | 5 | air |  |
| 5 | 36.935 | 1.2 | 1.713 / 53.97 | element 3 |
| 6 | 12.047 | 3.2 | air |  |
| 7 | 146.392 | 3.2 | 1.80458 / 25.49 | element 4 |
| 8 | -56.052 | 1.3 | 1.7481 / 52.28 | element 5 |
| 9 | 10.566 | 5 | 1.6727 / 32.16 | element 6 |
| 10 | -35.743 | 0.1 | air |  |
| 11 | 39.235 | 3.3 | 1.6727 / 32.16 | element 7 |
| 12 | 597.045 | 1.5 | air |  |
| 13 | -36.762 | 3.2 | 1.58267 / 46.46 | element 8 |
| 14 | -14.665 | 2.6 | air |  |
| 15 | -32.15 | 3.5 | 1.77279 / 49.44 | element 9 |
| 16 | -10.048 | 1.1 | 1.79504 / 28.61 | element 10 |
| 17 | 52.115 | 1 | air |  |
| 18 | 59.969 | 3 | 1.5186 / 70.08 | element 11 |
| 19 | -20.708 | 3.623 | air |  |
| 20 | -50 | 1.2 | 1.49108 / 57.57 | element 12 |
| 21 | -50 | 1.2 | air | asphere |
| 22 | -38.396 | 4 | 1.5186 / 70.08 | element 13 |
| 23 | -17.634 | 38.021517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | 3.994E-05 | -4.918E-08 | 1.319E-09 | -7.495E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.442 | mm | 0.0818 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.981 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 19 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
