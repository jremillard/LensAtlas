# Zoom lens, 7 elements, 8.01 to 23.21 mm, f/1.84 to 3.45

- lens: US7474472B2/example-4
- source: US7474472B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.01 to 23.21
- f_number: 1.84 to 3.45
- half_field_deg: 30.375 to 10.635
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 7 elements and 6 aspheric surfaces. The focal length is 8.01 to 23.21 mm at f/1.84 to
3.45. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.01 | 1.84 | 30.375 | 18.51 | 7.22 | 1.35 | 2.03 |
| 2 | 13.55 | 2.41 | 18.06 | 7.09 | 12 | 3.07 | 1.09 |
| 3 | 23.21 | 3.45 | 10.635 | 1.6 | 23.05 | 2.29 | 0.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.705 | 0.85 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 8.879 | 2.38 | air | asphere |
| 3 | 21.569 | 2.3 | 2.0033 / 28.27 | element 2 |
| 4 | 202364.298 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 8.22 | 2.8 | 1.59201 / 67.02 | element 3, asphere |
| 7 | -47.063 | 0.1 | air | asphere |
| 8 | 9.799 | 2.4 | 1.883 / 40.76 | element 4 |
| 9 | -111.185 | 0.53 | 1.76182 / 26.52 | element 5 |
| 10 | 4.926 | d10 | air |  |
| 11 | 25.699 | 2.3 | 1.52542 / 55.78 | element 6 |
| 12 | -22.867 | d12 | air | asphere |
| 13 | -34.483 | 0.8 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -21.613 | d14 | air |  |
| 15 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.37307E-05 | -9.72817E-07 | 4.31496E-08 | -4.1146E-10 | -1.01966E-11 |
| 2 | -0.674 | -1.76528E-04 | -1.06503E-06 | 4.02343E-08 | 2.29184E-10 | -1.01966E-11 |
| 6 | -0.21 | -1.2113E-04 | -8.55663E-07 | -3.16534E-08 | 1.27827E-09 | 0 |
| 7 | 0 | 1.09439E-04 | -8.89418E-07 | 7.17937E-09 | 8.91942E-10 | 0 |
| 12 | 0 | -8.69778E-05 | 8.22798E-06 | -3.15609E-07 | 4.7002E-09 | 0 |
| 13 | 0 | -7.46044E-04 | 2.71091E-05 | -7.30692E-07 | 9.34974E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.01 | mm | 0.032 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.55 | mm | 0.0542 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 23.21 | mm | 0.0928 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
