# Zoom lens, 12 elements, 4.31 to 42.12 mm, f/1.65 to 2.88

- lens: US6606202B2/example-4
- source: US6606202B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.31 to 42.12
- f_number: 1.65 to 2.88
- half_field_deg: 24.35 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.31 to 42.12 mm at
f/1.65 to 2.88, with a half field of 24.35 to 3.1 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.31 | 1.65 | 24.35 | 1.03 | 20.81 | 3.82 | 3.02 | 1.785848 |
| 2 | 5.31 | not given | not given | 3.9 | 17.94 | 3.21 | 3.63 | 1.785018 |
| 3 | 17.7 | not given | not given | 15.37 | 6.46 | 1.13 | 5.71 | 1.78608 |
| 4 | 42.12 | 2.88 | 3.1 | 20.15 | 1.68 | 4.14 | 2.7 | 1.785705 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.565 | 1.45 | 1.84666 / 23.9 | element 1 |
| 2 | 25.04 | 7.24 | 1.48749 / 70.2 | element 2 |
| 3 | -203.743 | 0.2 | air |  |
| 4 | 21.679 | 3.65 | 1.7725 / 49.6 | element 3 |
| 5 | 59.17 | d5 | air |  |
| 6 | 82.998 | 0.6 | 1.84666 / 23.9 | element 4 |
| 7 | 5.153 | 2.53 | air |  |
| 8 | -14.931 | 0.5 | 1.83481 / 42.7 | element 5 |
| 9 | 45.695 | 0.41 | air |  |
| 10 | 12.315 | 2.71 | 1.84666 / 23.9 | element 6 |
| 11 | -11.907 | 0.5 | 1.48749 / 70.2 | element 7 |
| 12 | 18.654 | d12 | air |  |
| 13 | infinity | 3.3 | air | stop |
| 14 | 11.96 | 2.05 | 1.8061 / 40.7 | element 8, asphere |
| 15 | 145.708 | 3.12 | air |  |
| 16 | 18.859 | 0.5 | 1.84666 / 23.9 | element 9 |
| 17 | 6.813 | 2.94 | 1.48749 / 70.2 | element 10 |
| 18 | -59.298 | 1.11 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 14.619 | 2.4 | 1.7433 / 49.3 | element 11, asphere |
| 21 | -14.858 | 0.5 | 1.84666 / 23.9 | element 12 |
| 22 | -202.34 | d22 | air |  |
| 23 | infinity | 3.6 | 1.51633 / 64.1 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.78389 | -2.9588E-06 | -2.9295E-07 | 1.155E-08 | -3.5684E-11 |
| 20 | 0.58552 | -4.251E-05 | 9.2171E-07 | 1.1404E-08 | -7.2359E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.31 | mm | 0.0172 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.31 | mm | 0.0212 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 42.12 | mm | 0.168 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
