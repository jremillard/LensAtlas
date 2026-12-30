# Zoom lens, 6 elements, 5.93 to 11.87 mm, f/2.64 to 5

- lens: US7248418B2/example-9
- source: US7248418B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 11.87
- f_number: 2.64 to 5
- half_field_deg: 26.8 to 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.93 to 11.87 mm
at f/2.64 to 5, with a half field of 26.8 to 14.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.93 | 2.64 | 26.8 | 6.49 | 3.69 | 1 | 0.597722 |
| 2 | 8.31 | not given | not given | 4.5 | 1.84 | 4.84 | 0.588844 |
| 3 | 11.87 | 5 | 14.2 | 0.5 | 0.49 | 10.19 | 0.601748 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.912 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 6.375 | 2.5 | air |  |
| 3 | infinity | 8.5 | 1.49171 / 57.4 |  |
| 4 | infinity | 1 | 1.49171 / 57.4 | element 2 |
| 5 | -17.336 | d5 | air | asphere |
| 6 | infinity | 0.7 | air | stop |
| 7 | 322.434 | 1.7 | 1.49171 / 57.4 | element 3, asphere |
| 8 | -8.961 | 0.15 | air |  |
| 9 | 17.52 | 3.2 | 1.84666 / 23.8 | element 4 |
| 10 | 7.208 | 0.1 | air |  |
| 11 | 10.962 | 1.8 | 1.696797 / 55.5 | element 5 |
| 12 | -6.532 | d12 | air |  |
| 13 | 41.137 | 0.8 | 1.806098 / 40.9 | element 6 |
| 14 | 5.701 | d14 | air | asphere |
| 15 | infinity | 0.6 | 1.806098 / 40.9 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -48.1713 | -9.7398E-04 | 5.78651E-05 | -2.13889E-06 | 4.60793E-08 |
| 7 | -755840 | -6.77442E-04 | -6.21837E-05 | -5.42421E-05 | 1.10957E-05 |
| 14 | 2.99027 | -2.40642E-03 | 3.74033E-05 | -3.472E-05 | -1.26362E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 8.31 | mm | 0.0332 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 11.87 | mm | 0.0475 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
