# Zoom lens, 6 elements, 24 to 48 mm, f/4.3 to 8.59

- lens: US6384986B1/example-8
- source: US6384986B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 48
- f_number: 4.3 to 8.59
- half_field_deg: 35.7 to 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 2 aspheric surfaces. The focal length is 24 to 48 mm at f/4.3 to 8.59,
with a half field of 35.7 to 19.8 degrees. The table gives 3 positions.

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
| 1 | 24 | 4.3 | 35.7 | 5.4 | 6.326103 |
| 2 | 31.13 | not given | not given | 3.08 | 12.932066 |
| 3 | 48 | 8.59 | 19.8 | 0.34 | 28.532276 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.307 | 1.25 | 1.60342 / 38 | element 1 |
| 2 | 15.576 | 1.1 | air |  |
| 3 | -13.492 | 0.8 | 1.84666 / 23.8 | element 2 |
| 4 | -28.985 | 0.85 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | -40.342 | 1.3 | 1.58306 / 30.2 | element 3 |
| 7 | -48.693 | 0.2 | air | asphere |
| 8 | 19.747 | 2.5 | 1.51633 / 64.2 | element 4 |
| 9 | -10.539 | d9 | air |  |
| 10 | -29.118 | 1.9 | 1.58306 / 30.2 | element 5, asphere |
| 11 | -23.584 | 4.52 | air |  |
| 12 | -7.278 | 1.1 | 1.712995 / 53.9 | element 6 |
| 13 | -29.059 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 2.57305E-04 | 4.58244E-06 | -1.08442E-07 | 5.15567E-09 | 1.13743E-10 |
| 10 | 0 | 1.83292E-04 | -3.38731E-06 | 3.70586E-07 | -1.05634E-08 | 1.13743E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 31.13 | mm | 0.125 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
