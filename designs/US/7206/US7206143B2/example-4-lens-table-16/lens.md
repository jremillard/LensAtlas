# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-4-lens-table-16
- source: US7206143B2
- example: Example 4 lens table 16, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 3.2149 | 1.0183 | 1.52542 / 55 | element 1, asphere |
| 3 | -2.8101 | 0.2 | air |  |
| 4 | -3.0754 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 4.1691 | 0.38 | air |  |
| 6 | -12.9082 | 1.029 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.8135 | 0.3128 | air | asphere |
| 8 | 1.6624 | 0.8856 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.4016 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.2823 | -0.012738 | 0.0068177 | -0.010899 |  |
| 4 | 0 | -0.0057451 | 0.018548 | -3.8413e-05 |  |
| 6 | -1143.1884 | 0.042933 | -0.0095662 | 0.00099442 |  |
| 7 | -1.8506 | 0.0023128 | 0.0068882 | -0.00012398 |  |
| 8 | -3.7046 | -0.0064475 | -0.0026524 | 0.00069705 | -3.8784e-05 |
| 9 | -2.8662 | -0.012113 | 6.52e-05 | 8.6272e-05 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 4 lens table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
