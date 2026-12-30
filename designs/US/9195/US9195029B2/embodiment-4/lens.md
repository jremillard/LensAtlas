# Miniature camera lens, 6 elements, 4.44 mm

- lens: US9195029B2/embodiment-4
- source: US9195029B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.44 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air |  |
| 2 | 2.9748 | 0.641 | 1.547 / 56.1 | element 1, asphere |
| 3 | -6.5505 | 0.122 | air | asphere |
| 4 | -8.9024 | 0.407 | 1.547 / 56.1 | element 2, asphere |
| 5 | -2.7695 | 0.1 | air | asphere |
| 6 | -2.7861 | 0.406 | 1.62 / 25.6 | element 3, asphere |
| 7 | -123.3492 | 0.662 | air | asphere |
| 8 | -1.7683 | 0.678 | 1.547 / 56.1 | element 4, asphere |
| 9 | -1.6417 | 0.1 | air | asphere |
| 10 | 4.085 | 0.458 | 1.547 / 56.1 | element 5, asphere |
| 11 | 3.2046 | 0.26 | air | asphere |
| 12 | 1.7027 | 0.682 | 1.547 / 56.1 | element 6, asphere |
| 13 | 1.3148 | 0.403 | air | asphere |
| 14 | infinity | 0.3 | 1.519 / 64.2 |  |
| 15 | infinity | 0.754 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.000 | -0.028 | -0.008 | -0.042 | 0.035 | -0.027 | 0.001 |
| 3 | 23.455 | -0.036 | -0.020 | -0.030 | 0.024 | -0.008 | 0 |
| 4 | 48.956 | -0.018 | -0.006 | -0.027 | 0.026 | -0.002 | 0 |
| 5 | -1.334 | -0.020 | 0.006 | -0.017 | 0.019 | -0.006 | 0 |
| 6 | 0.000 | 0.026 | -0.019 | 0.013 | 0.007 | -0.003 | -0.001 |
| 7 | 0.000 | 0.035 | -0.021 | 0.011 | -0.002 | 0.001 | 0 |
| 8 | -4.450 | -0.084 | 0.061 | -0.020 | 0.009 | -0.002 | 0 |
| 9 | -0.592 | -0.022 | 0.044 | -0.015 | 0.007 | -0.001 | 0 |
| 10 | -1.344 | -0.004 | -0.002 | 0 | 0 | 0 | 0 |
| 11 | -4.858 | -0.001 | -0.001 | 0 | 0 | 0 | 0 |
| 12 | -4.645 | -0.076 | 0.026 | -0.006 | 0.001 | 0 | 0 |
| 13 | -3.752 | -0.054 | 0.014 | -0.003 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.43963 | mm | 0.0178 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface with power |  | 1.45486 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent says only that it is in front of the first lens. Row 1 of the table is a plane
  0.03 in front of it and is taken as the stop.
- Aspheric terms: the patent prints only three decimals, so real rays do not focus sharply.
- Index: the patent does not say for which light it is. 1.519 with an Abbe number of 64.2 is the
  glass that has 1.5168 at the d line, and 1.547 the plastic that has 1.544 there, so the indexes
  are those at the e line (546.1 nm).
- K is taken as the usual conic constant, because the text does not give the aspheric formula.
