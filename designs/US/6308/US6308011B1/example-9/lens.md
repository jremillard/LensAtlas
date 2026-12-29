# Zoom lens, 8 elements, 1 to 2.48 mm, f/2.83 to 4.2

- lens: US6308011B1/example-9
- source: US6308011B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.48
- f_number: 2.83 to 4.2
- half_field_deg: 36.93 to 16.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 8 elements and 2 aspheric surfaces. The focal length is 1 to 2.48 mm at f/2.83 to
4.2, with a half field of 36.93 to 16.84 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.83 | 36.93 | 3.26 | 0.77 | 0.400604 |
| 2 | 1.89 | not given | not given | 1.09 | 1.86 | 0.401759 |
| 3 | 2.48 | 4.2 | 16.845 | 0.51 | 2.59 | 0.398235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.1364 | 0.2004 | 1.7433 / 49.2 | element 1, asphere |
| 2 | 1.7637 | 0.6389 | air |  |
| 3 | 20.1622 | 0.1754 | 1.6968 / 55.5 | element 2 |
| 4 | 1.9267 | 0.1503 | air |  |
| 5 | 2.8657 | 0.4259 | 1.84666 / 23.8 | element 3 |
| 6 | 12.4953 | d6 | air |  |
| 7 | infinity | 0.1002 | air | stop |
| 8 | 1.0517 | 0.4259 | 1.834 / 37.2 | element 4 |
| 9 | -96.0772 | 0.0401 | air |  |
| 10 | -3.8744 | 0.1253 | 1.80518 / 25.4 | element 5 |
| 11 | 0.9252 | 0.1152 | air |  |
| 12 | 2.0564 | 0.3507 | 1.72 / 50.2 | element 6 |
| 13 | -2.9654 | d13 | air |  |
| 14 | -2.4945 | 0.1253 | 1.69895 / 30.1 | element 7 |
| 15 | -7.1105 | 0.0326 | air |  |
| 16 | 2.5129 | 0.476 | 1.6779 / 55.3 | element 8 |
| 17 | -5.0857 | 0.2505 | air | asphere |
| 18 | infinity | 0.8769 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.41622E-02 | -1.25909E-03 | 4.31017E-04 |
| 17 | 0 | 2.88443E-02 | 1.55249E-02 | 1.66463E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 1.89 | mm | 0.00756 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 2.48 | mm | 0.00992 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
