# Miniature camera lens, 6 elements, 4.84 mm, f/1.8

- lens: US11366287B2/embodiment-1
- source: US11366287B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.84 mm at f/1.8.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.83 | 0.849 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 5.985 | 0.083 | air | asphere |
| 3 | 6.526 | 0.265 | 1.67 / 19.39 | element 2, asphere |
| 4 | 4.249 | 0.55 | air | asphere |
| 5 | 50.133 | 0.366 | 1.6153 / 25.94 | element 3, asphere |
| 6 | 2.528 | 0.06 | air | asphere |
| 7 | 2.061 | 0.3 | 1.6153 / 25.94 | element 4, asphere |
| 8 | 4.252 | 0.219 | air | asphere |
| 9 | 17.296 | 0.954 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -2.046 | 0.648 | air | asphere |
| 11 | -6.837 | 0.392 | 1.5438 / 56.03 | element 6, asphere |
| 12 | 2.136 | 0.34 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.513 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.25361 | 0.0011442 | 0.028561 | -0.05941 | 0.07626 | -0.054538 | 0.020722 | -0.0033627 |
| 2 | -2.0945 | -0.07885 | 0.072959 | -0.063722 | 0.063909 | -0.051475 | 0.022564 | -0.0040207 |
| 3 | 12 | -0.10959 | 0.081004 | 0.0060573 | -0.034191 | 0.010801 | 0.0044222 | -0.0018597 |
| 4 | 9.8761 | -0.052966 | 0.020387 | 0.1421 | -0.30856 | 0.33053 | -0.18638 | 0.045622 |
| 5 | -10 | -0.11773 | 0.16709 | -0.32245 | 0.29045 | -0.10242 | -0.022528 | 0.018527 |
| 6 | -7.0341 | -0.59086 | 1.3567 | -2.3451 | 2.6282 | -1.9591 | 0.94346 | -0.26594 |
| 7 | -11.225 | -0.58931 | 1.0391 | -1.2914 | 0.99891 | -0.45828 | 0.11537 | -0.012529 |
| 8 | -22.128 | -0.26845 | 0.27517 | -0.17611 | 0.073571 | -0.017036 | 0.0012619 | 2.1187E-04 |
| 9 | 10 | -0.058935 | 0.056076 | -0.022722 | -0.0032061 | 0.0060822 | -0.0022948 | 4.2565E-04 |
| 10 | -1.9632 | 0.039555 | -0.019323 | 0.016034 | -0.0094091 | 0.0035036 | -8.2048E-04 | 1.1653E-04 |
| 11 | 2.0536 | -0.11508 | 0.065467 | -0.032517 | 0.011882 | -0.0026815 | 3.6751E-04 | -3.003E-05 |
| 12 | -12.952 | -0.050722 | 0.015174 | -0.0033252 | 2.2941E-04 | 7.7607E-05 | -2.3066E-05 | 2.6849E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0.033315 | 0 |
| 7 | 0 | 0 |
| 8 | -3.367E-05 | 0 |
| 9 | -4.0515E-05 | 1.5907E-06 |
| 10 | -9.1677E-06 | 3.0652E-07 |
| 11 | 1.3497E-06 | -2.5723E-08 |
| 12 | -1.4905E-07 | 3.2393E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0243 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The last aspheric terms were missing here. The table is now complete, from the text of the patent.
- The focal length 4.854 mm of the first reading belongs to another embodiment. The table of values
  prints 4.84 mm for embodiment 1; the lens table gives 4.861 mm.
- The F-number 1.8 is the one printed for embodiment 1 in the table that compares the embodiments.
