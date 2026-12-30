# Zoom lens, 12 elements, 6.9 to 68.2 mm, f/2.88 to 4.6

- lens: US8462441B2/example-2
- source: US8462441B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 68.2
- f_number: 2.88 to 4.6
- half_field_deg: 30.1 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 6.9 to 68.2 mm at f/2.88 to 4.6, with a half field of 30.1 to
3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 13, at the distance s13 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | s13 | d5 | d13 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.9 | 2.88 | 30.1 | 27.12 | 0.6 | 27.52 | 10.94 | 11.17 | 0.595529 |
| 2 | 21.2 | 3.93 | 10.1 | 12 | 15.72 | 12.4 | 4.89 | 17.22 | 0.592453 |
| 3 | 68.2 | 4.6 | 3.1 | 2.2 | 25.52 | 2.6 | 9.33 | 12.78 | 0.518435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.213 | 1.1 | 1.846 / 23.8 | element 1 |
| 2 | 31.474 | 4.24 | 1.497 / 81.6 | element 2 |
| 3 | -103.743 | 0.2 | air |  |
| 4 | 24.372 | 2.7 | 1.835 / 42.7 | element 3 |
| 5 | 53.725 | d5 | air |  |
| 6 | 99.413 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 6.487 | 0.05 | 1.513 / 53.8 | element 5 |
| 8 | 6.297 | 2.87 | air | asphere |
| 9 | -16.684 | 0.6 | 1.834 / 37.2 | element 6 |
| 10 | 30.23 | 0.2 | air |  |
| 11 | 15.423 | 2.64 | 1.805 / 25.4 | element 7 |
| 12 | -15.423 | 0.6 | 1.729 / 54.7 | element 8 |
| 13 | -37.367 | d13 | air |  |
| 14 | 13.063 | 2.8 | 1.583 / 59.5 | element 9, asphere |
| 15 | -19.067 | 3 | air | asphere |
| 16 | 42.064 | 1.43 | 1.497 / 81.6 | element 10 |
| 17 | -60.498 | 0.6 | 1.846 / 23.8 | element 11 |
| 18 | 15.432 | d18 | air |  |
| 19 | 23.348 | 2.14 | 1.487 / 70.4 | element 12, asphere |
| 20 | -23.348 | d20 | air | asphere |
| 21 | infinity | 1.6 | 1.516 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -3.3913E-05 | -1.4062E-05 | 1.5279E-06 | -8.4933E-08 | 1.6893E-09 |
| 14 | 0 | -1.4674E-04 | 4.3937E-07 | -1.6475E-07 | -7.3812E-10 | 0 |
| 15 | 0 | -2.4026E-06 | 1.3242E-06 | -2.4342E-07 | 1.6029E-09 | 0 |
| 19 | 0 | -1.7041E-05 | 2.7531E-06 | -1.7554E-07 | -9.7651E-10 | 0 |
| 20 | 0 | 5.1621E-05 | 4.1212E-06 | -2.3017E-07 | 1.9175E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.595 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 21.2 | mm | 0.0848 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.594 | mm | 0.0106 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.603 | mm | 0.0341 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 0.518435). The
  patent means something else, or the number was misread.
- Stop: the text puts it 0.4 mm in front of surface 14. s13 in the table is d13 less 0.4 mm.
