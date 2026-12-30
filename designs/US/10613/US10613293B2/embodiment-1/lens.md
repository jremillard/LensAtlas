# Camera lens, 6 elements, 4.048 mm, f/2.2

- lens: US10613293B2/embodiment-1
- source: US10613293B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.048
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 4.048 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.998 | 0.423 | 1.5449 / 55.93 | element 1, asphere |
| 2 | 6.572 | 0.038 | air | asphere |
| 3 | 3.145 | 0.22 | 1.6397 / 23.53 | element 2, asphere |
| 4 | 2.841 | 0.321 | air | asphere |
| 5 | -4.331 | 0.21 | 1.9229 / 18.9 | element 3, asphere |
| 6 | -13.223 | 0.099 | air | asphere |
| 7 | 4.995 | 0.494 | 1.5352 / 56.09 | element 4, asphere |
| 8 | -17.238 | 0.74 | air | asphere |
| 9 | 10.23 | 0.752 | 1.5352 / 56.09 | element 5, asphere |
| 10 | -1.664 | 0.668 | air | asphere |
| 11 | -1.924 | 0.321 | 1.7292 / 54.68 | element 6, asphere |
| 12 | 4.762 | 0.192 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.046223 | -0.0029411 | 0.0033075 | -0.027668 | 0.011149 | 0.0057022 | -0.010949 | 0 |
| 2 | -100 | 0.008625 | -0.035007 | 0.0010132 | 0.0028522 | 0.0013387 | -0.0050355 | -3.3805E-04 |
| 3 | 1.8966 | -0.0075752 | -0.018862 | 0.011926 | 0.0088579 | 3.2083E-04 | -6.2051E-04 | -6.7552E-04 |
| 4 | -0.1425 | -0.028141 | -0.0065583 | -0.0080172 | -0.0017902 | 0.0016949 | 0.0018291 | -0.0034216 |
| 5 | 5.5167 | -0.01476 | -0.021066 | -0.0062765 | -0.0026548 | -0.0031085 | -3.7424E-04 | 0.0022668 |
| 6 | 60.891 | -0.0094938 | 0.014678 | 0.0077526 | 4.2097E-04 | 1.7706E-04 | -1.8883E-05 | 1.4619E-04 |
| 7 | -636.58 | -0.09622 | 0.039815 | -0.0016391 | 1.2881E-04 | 0.0011866 | -1.4036E-04 | -3.6169E-04 |
| 8 | -381.27 | -0.10709 | 0.01289 | -0.004954 | 0.0012745 | -6.2753E-04 | 1.4642E-05 | 1.6139E-04 |
| 9 | -9.638 | -0.026947 | 0.0050498 | -0.003022 | 2.313E-04 | -1.3057E-05 | 3.3696E-06 | 6.4533E-07 |
| 10 | -0.48062 | 0.048257 | 0.002168 | -0.0017299 | 2.108E-04 | 2.3089E-05 | -6.5425E-06 | 3.9286E-07 |
| 11 | -4.5998 | -0.03548 | 0.0067222 | 1.3428E-04 | -6.1387E-05 | -4.4008E-06 | 8.1611E-07 | -2.094E-08 |
| 12 | 4.3978 | -0.032435 | 0.0038454 | -2.8634E-04 | 3.0719E-06 | -3.9249E-06 | 8.4948E-07 | -4.5913E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.048 | mm | 0.0162 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
