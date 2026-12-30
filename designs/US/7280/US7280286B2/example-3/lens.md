# Zoom lens, 18 elements, 18.5 to 131 mm, f/3.5 to 5.9

- lens: US7280286B2/example-3
- source: US7280286B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.5 to 5.9
- half_field_deg: 40.45 to 6.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 18 elements and 2
aspheric surfaces. The focal length is 18.5 to 131 mm at f/3.5 to 5.9, with a half field of 40.45 to
6.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | s14 | d19 | d23 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.5 | 40.45 | 2.6 | 22.3 | 21.8 | 2.19 | 11.27 | 38.006358 |
| 2 | 50 | 4.8 | 16.2 | 24.07 | 10 | 9.5 | 8.89 | 4.58 | 54.537649 |
| 3 | 131 | 5.9 | 6.4 | 45.72 | 2.95 | 2.45 | 12.06 | 1.4 | 67.102102 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.9082 | 1.8 | 1.801 / 35 | element 1 |
| 2 | 49.687 | 9 | 1.48749 / 70.4 | element 2 |
| 3 | -224.791 | 0.1 | air |  |
| 4 | 46.956 | 6 | 1.62041 / 60.3 | element 3 |
| 5 | 316.9778 | d5 | air |  |
| 6 | 216.4231 | 0.05 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 206.1173 | 1.2 | 1.7725 / 49.6 | element 5 |
| 8 | 12.4404 | 5.34 | air |  |
| 9 | -37.9219 | 0.9 | 1.7725 / 49.6 | element 6 |
| 10 | 35.3821 | 0.1 | air |  |
| 11 | 23.8316 | 4.6 | 1.7552 / 27.5 | element 7 |
| 12 | -28.0304 | 0.1 | air |  |
| 13 | -27.3391 | 0.8 | 1.7725 / 49.6 | element 8 |
| 14 | -617.9568 | d14 | air |  |
| 15 | 27.3384 | 2.8 | 1.48749 / 70.4 | element 9 |
| 16 | -23.5648 | 0.1 | air |  |
| 17 | 27.017 | 3.2 | 1.497 / 81.6 | element 10 |
| 18 | -18.0824 | 0.8 | 1.8044 / 39.6 | element 11 |
| 19 | 271.523 | d19 | air |  |
| 20 | -31.5712 | 0.8 | 1.7725 / 49.6 | element 12 |
| 21 | 28.147 | 0.05 | air |  |
| 22 | 27.0514 | 2.6 | 1.7552 / 27.5 | element 13 |
| 23 | 330.4626 | d23 | air |  |
| 24 | 73.4933 | 0.05 | 1.55389 / 38.1 | element 14, asphere |
| 25 | 72.6785 | 1.1 | 1.7725 / 49.6 | element 15 |
| 26 | 24.2461 | 0.1 | air |  |
| 27 | 24.6955 | 7 | 1.6968 / 55.5 | element 16 |
| 28 | -24.4542 | 0.1 | air |  |
| 29 | -388.8859 | 4 | 1.5168 / 64.1 | element 17 |
| 30 | -28.741 | 1.45 | air |  |
| 31 | -17.9015 | 1.1 | 1.7552 / 27.5 | element 18 |
| 32 | -47.2127 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.0123E-05 | -7.1285E-08 | 1.9714E-10 | -2.5487E-13 |
| 24 | 0 | 1.5333E-06 | -2.031E-09 | 4.2995E-10 | -1.0927E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text puts the stop 0.5 mm in front of the first surface of the third lens group, surface 15,
  and it moves with that group.
