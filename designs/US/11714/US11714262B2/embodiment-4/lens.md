# Camera lens, 5 elements, 3.294 mm

- lens: US11714262B2/embodiment-4
- source: US11714262B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.294
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.294 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.136 | 1.453 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 19.709 | 0.145 | air | asphere |
| 3 | 1.951 | 0.2 | 1.67 / 19.39 | element 2, asphere |
| 4 | 1.853 | 0.277 | air | asphere |
| 5 | -2.18 | 0.2 | 1.67 / 19.39 | element 3, asphere |
| 6 | -3.115 | 0.03 | air | asphere |
| 7 | 3.482 | 0.488 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -1.952 | 0.379 | air | asphere |
| 9 | 4.324 | 0.315 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 0.858 | 0.364 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.338 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.247 | 0.097552 | 0.62937 | -9.6447 | 74.553 | -358.23 | 1084.8 | -2009.1 |
| 2 | 473.61 | -0.6417 | 3.6662 | -22.413 | 92.395 | -255.16 | 465.83 | -535.52 |
| 3 | -99 | -0.12014 | -0.99078 | 2.9379 | -5.1927 | 0.17152 | 24.599 | -50.459 |
| 4 | -98.79 | 0.066436 | -0.80274 | 2.796 | -6.772 | 11.163 | -11.566 | 7.3503 |
| 5 | -13.733 | -0.54504 | 5.4832 | -2.1579 | 52.118 | -82.792 | 87.151 | -58.756 |
| 6 | -23.673 | -0.19557 | 1.9805 | -5.159 | 5.1194 | 0.94201 | -6.8101 | 6.3539 |
| 7 | -6.4085 | 0.16978 | -1.0057 | 3.6857 | -7.6347 | 9.5976 | -7.535 | 3.5991 |
| 8 | -0.092366 | 0.37504 | -1.2052 | 2.8921 | -3.4123 | 2.262 | -0.89831 | 0.21297 |
| 9 | -150 | -0.39758 | -0.031943 | 0.44211 | -0.36734 | 0.14434 | -0.030686 | 0.0033659 |
| 10 | -5.0232 | -0.25077 | 0.22969 | -0.18174 | 0.11588 | -0.051794 | 0.014835 | -0.0025743 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2076.8 | -917.56 |
| 2 | 349.26 | -98.199 |
| 3 | 41.541 | -12.639 |
| 4 | -2.7747 | 0.51404 |
| 5 | 23.012 | -3.9873 |
| 6 | -2.6042 | 0.41474 |
| 7 | -0.95734 | 10.879 |
| 8 | -0.027832 | 0.0015428 |
| 9 | -1.399E-04 | -1.5102E-06 |
| 10 | 2.4597E-04 | -9.91435E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.294 | mm | 0.0132 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
