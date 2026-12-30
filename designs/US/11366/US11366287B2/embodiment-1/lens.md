# Miniature camera lens, 6 elements, 4.854 mm, f/2.25

- lens: US11366287B2/embodiment-1
- source: US11366287B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.854
- f_number: 2.25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.854 mm at f/2.25.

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

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.25361 | 0.0011442 | 0.028561 | -0.05941 | 0.07626 |
| 2 | -2.0945 | -0.07885 | 0.072959 | -0.063722 | 0.063909 |
| 3 | 12 | -0.10959 | 0.081004 | 0.0060573 | -0.034191 |
| 4 | 9.8761 | -0.052966 | 0.020387 | 0.1421 | -0.30856 |
| 5 | -10 | -0.11773 | 0.16709 | -0.32245 | 0.29045 |
| 6 | -7.0341 | -0.59086 | 1.3567 | -2.3451 | 2.6282 |
| 7 | -11.225 | -0.58931 | 1.0391 | -1.2914 | 0.99891 |
| 8 | -22.128 | -0.26845 | 0.27517 | -0.17611 | 0.073571 |
| 9 | 10 | -0.058935 | 0.056076 | -0.022722 | -0.0032061 |
| 10 | -1.9632 | 0.039555 | -0.019323 | 0.016034 | -0.0094091 |
| 11 | 2.0536 | -0.11508 | 0.065467 | -0.032517 | 0.011882 |
| 12 | -12.952 | -0.050722 | 0.015174 | -0.0033252 | 2.2941E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.854 | mm | 0.0194 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
