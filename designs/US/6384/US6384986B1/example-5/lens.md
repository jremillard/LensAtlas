# Zoom lens, 6 elements, 38 to 80 mm, f/4.6 to 9.68

- lens: US6384986B1/example-5
- source: US6384986B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 80
- f_number: 4.6 to 9.68
- half_field_deg: 29.65 to 15.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 2 aspheric surfaces. The focal length is 38 to 80 mm at f/4.6 to 9.68,
with a half field of 29.65 to 15.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.65 | 10.49 | 11.938138 |
| 2 | 50.4 | not given | not given | 6.83 | 23.301388 |
| 3 | 80 | 9.68 | 15.15 | 2.64 | 50.660164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.311 | 2 | 1.51633 / 64.2 | element 1 |
| 2 | 41.529 | 1.01 | air |  |
| 3 | -25.539 | 1 | 1.834 / 37.2 | element 2 |
| 4 | 28.98 | 0.62 | air |  |
| 5 | -98.111 | 1.7 | 1.73077 / 40.6 | element 3, asphere |
| 6 | -33.715 | 2.06 | air |  |
| 7 | 42.504 | 3 | 1.51633 / 64.2 | element 4 |
| 8 | -12.055 | 0.6 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -42.797 | 2.5 | 1.688931 / 31.1 | element 5, asphere |
| 11 | -24.091 | 4.24 | air |  |
| 12 | -9.806 | 1.2 | 1.772499 / 49.6 | element 6 |
| 13 | -40.154 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.17799E-04 | -9.04097E-07 | -8.60595E-09 | 0 |
| 10 | 0 | 6.87992E-05 | -1.0668E-07 | 1.37147E-08 | -8.45566E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 50.4 | mm | 0.202 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
