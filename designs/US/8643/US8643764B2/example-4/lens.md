# Zoom lens, 10 elements, 6.05 to 23.46 mm, f/1.83 to 3.6

- lens: US8643764B2/example-4
- source: US8643764B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.05 to 23.46
- f_number: 1.83 to 3.6
- half_field_deg: 39.775 to 10.995
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus using zoom lens". It
has 10 elements and 6 aspheric surfaces. The focal length is 6.05 to 23.46 mm at f/1.83 to 3.6, with
a half field of 39.77 to 10.99 degrees. The table gives 5 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.05 | 1.83 | 39.775 | 32.23 | 4.94 | 3.64 | 2.636622 |
| 2 | 8.49 | 2.04 | 29.505 | 19.19 | 7.27 | 4.55 | 2.640158 |
| 3 | 11.88 | 2.36 | 21.545 | 10.76 | 11.98 | 5.07 | 2.633201 |
| 4 | 16.7 | 2.75 | 15.53 | 3.46 | 17.25 | 7.45 | 2.627325 |
| 5 | 23.46 | 3.6 | 10.995 | 2.04 | 31.53 | 3.53 | 2.610009 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -153.38 | 1.2 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 10.688 | 6.2 | air | asphere |
| 3 | 25.676 | 1.97 | 1.94595 / 17.98 | element 2 |
| 4 | 65.236 | d4 | air |  |
| 5 | infinity | 0.34 | air | stop |
| 6 | 19.232 | 2.01 | 1.7432 / 49.34 | element 3, asphere |
| 7 | -143.531 | 0.1 | air | asphere |
| 8 | 7.995 | 2.6 | 1.816 / 46.62 | element 4 |
| 9 | 13.368 | 0.86 | 1.80518 / 25.42 | element 5 |
| 10 | 5.94 | 1.98 | air |  |
| 11 | -500 | 0.7 | 1.72151 / 29.23 | element 6 |
| 12 | 13.109 | 2.5 | 1.51633 / 64.14 | element 7 |
| 13 | -18.855 | 0.5 | air | asphere |
| 14 | infinity | 0.1 | 1.51 / 57 |  |
| 15 | infinity | d15 | air |  |
| 16 | 27.081 | 2.9 | 1.72916 / 54.68 | element 8 |
| 17 | -22.521 | 0.7 | 1.7552 / 27.51 | element 9 |
| 18 | -85.481 | d18 | air |  |
| 19 | 42.501 | 1.5 | 1.58313 / 59.38 | element 10, asphere |
| 20 | 5293.592 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.37238E-05 | -6.54835E-07 | 4.03157E-09 | -1.09254E-11 |
| 2 | -0.946 | 5.66356E-05 | -2.14616E-07 | 0 | 0 |
| 6 | -1.084 | -1.19254E-05 | -5.23897E-07 | 0 | 0 |
| 7 | 0 | 1.80444E-06 | -4.52219E-07 | 0 | 0 |
| 13 | 0 | 2.49051E-05 | -8.13475E-07 | 0 | 0 |
| 19 | 0 | -9.38811E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.49 | mm | 0.034 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 11.88 | mm | 0.0475 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 16.7 | mm | 0.0668 | printed | lens table of Example 4 in text.md |
| f_5 | focal length | position 5 | 23.46 | mm | 0.0938 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
