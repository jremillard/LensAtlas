# Zoom lens, 6 elements, 36 to 70 mm, f/4.6 to 7

- lens: US6384986B1/example-4
- source: US6384986B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 70
- f_number: 4.6 to 7
- half_field_deg: 31 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 2 aspheric surfaces. The focal length is 36 to 70 mm at f/4.6 to 7,
with a half field of 31 to 17.15 degrees. The table gives 3 positions.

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
| 1 | 36 | 4.6 | 31 | 8.48 | 12.502024 |
| 2 | 45.8 | not given | not given | 5.6 | 21.866069 |
| 3 | 70 | 7 | 17.15 | 1.96 | 44.875032 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.63 | 2 | 1.51633 / 64.2 | element 1 |
| 2 | 42.766 | 0.86 | air |  |
| 3 | -25.802 | 1 | 1.834 / 37.2 | element 2 |
| 4 | 35.747 | 0.86 | air |  |
| 5 | -39.287 | 1.7 | 1.73077 / 40.6 | element 3 |
| 6 | -32.58 | 1.6 | air | asphere |
| 7 | 28.869 | 4 | 1.51633 / 64.2 | element 4 |
| 8 | -11.409 | 0.6 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -36.939 | 2.5 | 1.73077 / 40.6 | element 5, asphere |
| 11 | -23.173 | 4.35 | air |  |
| 12 | -9.581 | 1.2 | 1.712995 / 53.8 | element 6 |
| 13 | -54.9 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.42641E-04 | 9.62281E-07 | 2.24512E-08 | 0 |
| 10 | 0 | 6.49244E-05 | -2.66451E-07 | 1.60957E-08 | -1.12373E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 45.8 | mm | 0.183 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
