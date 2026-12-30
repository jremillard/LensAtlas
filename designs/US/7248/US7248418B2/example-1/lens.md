# Zoom lens, 9 elements, 5.82 to 15.5 mm, f/2.34 to 5

- lens: US7248418B2/example-1
- source: US7248418B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.82 to 15.5
- f_number: 2.34 to 5
- half_field_deg: 27.3 to 10.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.82 to 15.5 mm
at f/2.34 to 5, with a half field of 27.3 to 10.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.82 | 2.34 | 27.3 | 2.51 | 7.3 | 2.68 | 1 | 0.603878 |
| 2 | 10.46 | not given | not given | 0.73 | 5.16 | 0.97 | 6.62 | 0.619422 |
| 3 | 15.5 | 5 | 10.95 | 1.19 | 0.8 | 0.49 | 11.01 | 0.622644 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.42 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 9.165 | 2.5 | air |  |
| 3 | infinity | 6.5 | 1.696797 / 55.5 |  |
| 4 | infinity | d4 | air |  |
| 5 | -13.555 | 0.7 | 1.696797 / 55.5 | element 2 |
| 6 | 50.746 | 1.3 | 1.834 / 37.2 | element 3 |
| 7 | -22.278 | d7 | air |  |
| 8 | infinity | 0.7 | air | stop |
| 9 | 5.953 | 1.7 | 1.733997 / 51.5 | element 4 |
| 10 | 20.439 | 0.25 | air |  |
| 11 | -13.273 | 1.7 | 1.719995 / 50.2 | element 5 |
| 12 | -3.864 | 0.6 | 1.800999 / 35 | element 6 |
| 13 | -38.096 | 0.2 | air |  |
| 14 | 13.106 | 1.7 | 1.48749 / 70.2 | element 7, asphere |
| 15 | -4.634 | d15 | air | asphere |
| 16 | 159.392 | 1.5 | 1.49171 / 57.4 | element 8, asphere |
| 17 | 112.51 | 0.6 | air | asphere |
| 18 | -3.771 | 0.7 | 1.729157 / 54.7 | element 9 |
| 19 | -18.062 | d19 | air |  |
| 20 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -23.9711 | -2.63697E-03 | -3.10017E-04 | -2.70261E-06 | -6.08507E-06 |
| 15 | 0.375824 | 3.45097E-04 | -1.78596E-04 | 1.09833E-05 | -4.36814E-06 |
| 16 | -4707610 | 6.47376E-03 | -2.44585E-04 | 1.35856E-04 | -1.02447E-05 |
| 17 | -3933610 | 5.70058E-03 | 2.84537E-04 | -2.77559E-05 | 2.99998E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.82 | mm | 0.0233 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.46 | mm | 0.0418 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 15.5 | mm | 0.062 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
