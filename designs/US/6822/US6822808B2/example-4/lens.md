# Zoom lens, 9 elements, 1 to 2 mm, f/2 to 3

- lens: US6822808B2/example-4
- source: US6822808B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- f_number: 2 to 3
- half_field_deg: 33 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 9 elements and 3 aspheric surfaces. The focal length is 1 to 2 mm at f/2 to 3, with a
half field of 33 to 17.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 33 | 1.88 | 0.91 | 0.39 | 0.141175 |
| 2 | 1.49 | not given | not given | 0.92 | 1.59 | 0.35 | 0.141548 |
| 3 | 2 | 3 | 17.6 | 0.41 | 2.26 | 0.32 | 0.142965 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.477 | 0.21 | 1.6747 / 54.9 | element 1 |
| 2 | 1.046 | 0.2 | air | asphere |
| 3 | 2.556 | 0.1 | 1.72825 / 28.5 | element 2 |
| 4 | 1.145 | 0.19 | air |  |
| 5 | 1.463 | 0.27 | 1.84666 / 23.8 | element 3 |
| 6 | 4.613 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 1.381 | 0.25 | 1.6935 / 53.2 | element 4 |
| 9 | 6.37 | 0.03 | air |  |
| 10 | 1.615 | 0.29 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -4.778 | 0.04 | air |  |
| 12 | -2.13 | 0.14 | 1.51633 / 64.1 | element 6 |
| 13 | 0.907 | 0.14 | air |  |
| 14 | -70.592 | 0.08 | 1.84666 / 23.8 | element 7 |
| 15 | 0.99 | 0.35 | 1.772499 / 49.6 | element 8 |
| 16 | -1.991 | d16 | air |  |
| 17 | 1.819 | 0.29 | 1.58313 / 59.5 | element 9, asphere |
| 18 | -38.968 | d18 | air |  |
| 19 | infinity | 0.43 | 1.54427 / 70.6 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.13188E-01 | 1.50616E-04 | -2.51746E-01 | 3.47476E-01 | -2.63121E-01 |
| 10 | 0 | -2.71823E-02 | 2.14414E-02 | -2.5264E-02 | 0 | 0 |
| 17 | 0 | -3.50857E-02 | 3.08965E-02 | 1.84237E-01 | -6.40556E-01 | 5.97621E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.49 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 2 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
