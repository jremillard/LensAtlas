# Zoom lens, 9 elements, 6.8 to 66.1 mm, f/2.9 to 4.9

- lens: US7430079B2/example-3
- source: US7430079B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.8 to 66.1
- f_number: 2.9 to 4.9
- half_field_deg: 32.695 to 3.215
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system using the same".
It has 9 elements and 4 aspheric surfaces. The focal length is 6.8 to 66.1 mm at f/2.9 to 4.9. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.8 | 2.9 | 32.695 | 0.5 | 30.54 | 5.74 | 5.9 |
| 2 | 21.31 | 3.5 | 9.95 | 16.23 | 12.36 | 7.82 | 7.77 |
| 3 | 66.1 | 4.9 | 3.215 | 21.83 | 1 | 26.8 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.071 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 18.303 | 5.9 | 1.7432 / 49.34 | element 2 |
| 3 | 787.55 | d3 | air |  |
| 4 | -354.88 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 9.906 | 3.8 | air |  |
| 6 | -19.516 | 0.8 | 1.883 / 40.76 | element 4 |
| 7 | 136.347 | 0.1 | air |  |
| 8 | 29.976 | 2.5 | 1.92286 / 20.88 | element 5 |
| 9 | -40.507 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 12.136 | 2.3 | 1.497 / 81.54 | element 6, asphere |
| 12 | -25.267 | 0.1 | air | asphere |
| 13 | 8.094 | 3.77 | 1.7432 / 49.34 | element 7 |
| 14 | 9.619 | 0.7 | 2.0017 / 20.64 | element 8 |
| 15 | 5.417 | d15 | air |  |
| 16 | 11.63 | 2 | 1.53113 / 55.8 | element 9, asphere |
| 17 | 89.127 | d17 | air | asphere |
| 18 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.89 | -2.43409E-04 | -9.55187E-06 | 2.84768E-07 | -1.66816E-08 |
| 12 | 4.073 | -4.71267E-05 | -7.23416E-06 | 1.62747E-07 | -1.2123E-08 |
| 16 | 1.512 | -4.92552E-05 | -1.74926E-06 | -7.82319E-08 | -1.02774E-09 |
| 17 | 0 | 1.81227E-04 | 1.98411E-06 | -3.04886E-07 | 4.71106E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 21.31 | mm | 0.0852 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 66.1 | mm | 0.264 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
