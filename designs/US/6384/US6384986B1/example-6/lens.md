# Zoom lens, 6 elements, 25 to 50 mm, f/4.3 to 8.6

- lens: US6384986B1/example-6
- source: US6384986B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 50
- f_number: 4.3 to 8.6
- half_field_deg: 34.6 to 19.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 2 aspheric surfaces. The focal length is 25 to 50 mm at f/4.3 to 8.6,
with a half field of 34.6 to 19.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 25 | 4.3 | 34.6 | 5.32 | 7.06212 |
| 2 | 32.3 | not given | not given | 3.14 | 13.692077 |
| 3 | 50 | 8.6 | 19.05 | 0.5 | 29.734307 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.396 | 1.2 | 1.581439 / 40.8 | element 1 |
| 2 | 15.838 | 1.1 | air |  |
| 3 | -13.743 | 0.9 | 1.84666 / 23.8 | element 2 |
| 4 | -27.528 | 0.85 | air |  |
| 5 | infinity | 1.35 | air | stop |
| 6 | -35.154 | 1.2 | 1.58306 / 30.2 | element 3 |
| 7 | -42.516 | 0.3 | air | asphere |
| 8 | 20.297 | 2.7 | 1.51633 / 64.2 | element 4 |
| 9 | -10.762 | d9 | air |  |
| 10 | -29.736 | 1.8 | 1.58306 / 30.2 | element 5, asphere |
| 11 | -23.585 | 4.39 | air |  |
| 12 | -7.186 | 1.1 | 1.712995 / 53.9 | element 6 |
| 13 | -29.269 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 2.5299E-04 | 2.11948E-06 | -1.31284E-07 | 1.50528E-08 | 1.15579E-10 |
| 10 | 0 | 1.83723E-04 | -3.42587E-06 | 3.7407E-07 | -1.05955E-08 | 1.15579E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 32.3 | mm | 0.129 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
