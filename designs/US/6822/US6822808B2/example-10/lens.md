# Zoom lens, 8 elements, 5 to 14.98 mm

- lens: US6822808B2/example-10
- source: US6822808B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 14.98
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 8 elements and 3 aspheric surfaces. The focal length is 5 to 14.98 mm. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | not given | not given | 14.64 | 4.83 | 3.55 | 0.918092 |
| 2 | 9.79 | not given | not given | 5.46 | 13.24 | 3.02 | 0.924306 |
| 3 | 14.98 | not given | not given | 2.12 | 21.64 | 2.51 | 0.910392 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.735 | 1.3 | 1.6747 / 54.9 | element 1 |
| 2 | 6.518 | 2.02 | air | asphere |
| 3 | 21.785 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 8.687 | 1.48 | air |  |
| 5 | 11.006 | 2 | 1.84666 / 23.9 | element 3 |
| 6 | 33.156 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 4.526 | 2.2 | 1.7433 / 49.3 | element 4, asphere |
| 9 | 11.087 | 0.6 | 1.69895 / 30.1 | element 5 |
| 10 | 3.873 | 0.75 | air |  |
| 11 | 10.369 | 0.5 | 1.84666 / 23.9 | element 6 |
| 12 | 6.401 | 1.8 | 1.60311 / 60.6 | element 7 |
| 13 | -19.975 | d13 | air |  |
| 14 | 12.11 | 1.5 | 1.48749 / 70.2 | element 8, asphere |
| 15 | -54.317 | d15 | air |  |
| 16 | infinity | 2.83 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.242523 | -5.97797E-04 | -1.56333E-06 | -7.09941E-07 | 2.27735E-08 | -6.39051E-10 |
| 8 | -0.127422 | -3.12555E-04 | -9.46539E-06 | 8.23854E-08 | -3.89693E-08 | 0 |
| 14 | 0 | -1.72597E-04 | 7.00489E-06 | -1.67824E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 9.79 | mm | 0.0392 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 14.98 | mm | 0.0599 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
