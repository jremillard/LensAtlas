# Zoom lens, 13 elements, 12.62 to 100.96 mm, f/3.74 to 6.37

- lens: US9448392B2/example-7
- source: US9448392B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.62 to 100.96
- f_number: 3.74 to 6.37
- half_field_deg: 45.48 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 7 aspheric surfaces. The focal length is 12.62 to 100.96 mm at f/3.74
to 6.37, with a half field of 45.48 to 6.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 12.62 | 3.74 | 45.475 | 0.88 | 26.84 | 2 | 5.44 |
| 2 | 35.69 | 5.33 | 17.005 | 15.6 | 10.43 | 6.78 | 12.81 |
| 3 | 100.96 | 6.37 | 6.17 | 32.56 | 0.8 | 10.9 | 14.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75 | 1.2 | 1.80518 / 25.42 | element 1 |
| 2 | 41.201 | 5.66 | 1.55332 / 71.68 | element 2 |
| 3 | 277.713 | 0.29 | air |  |
| 4 | 38.037 | 4.07 | 1.74264 / 50 | element 3 |
| 5 | 103.863 | d5 | air |  |
| 6 | 250.308 | 1 | 1.91082 / 35.25 | element 4 |
| 7 | 10.862 | 5.78 | air |  |
| 8 | -52.001 | 1 | 1.88202 / 37.22 | element 5, asphere |
| 9 | 137.953 | 0.56 | air | asphere |
| 10 | 39.159 | 3.39 | 1.94595 / 17.98 | element 6 |
| 11 | -37.205 | 1 | air |  |
| 12 | -26.598 | 1 | 1.9506 / 32.85 | element 7 |
| 13 | -169.156 | d13 | air |  |
| 14 | 14.895 | 2.83 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -31.596 | 2 | air | asphere |
| 16 | infinity | 2 | air | stop |
| 17 | 16.127 | 2.36 | 1.54244 / 59.25 | element 9 |
| 18 | -45.326 | 1 | 1.90366 / 31.32 | element 10 |
| 19 | 11.394 | 0.74 | air |  |
| 20 | 16.691 | 2.71 | 1.497 / 81.61 | element 11, asphere |
| 21 | -18.315 | d21 | air | asphere |
| 22 | -48.404 | 1 | 1.58313 / 59.38 | element 12 |
| 23 | 15.326 | d23 | air | asphere |
| 24 | -90.768 | 4.3 | 1.54946 / 47.66 | element 13 |
| 25 | -17.71 | 13.41 | air |  |
| 26 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -3.51589E-05 | 4.40664E-07 | -4.97029E-09 |
| 9 | 0 | -5.94813E-05 | 3.43562E-07 | -5.36428E-09 |
| 14 | -1.346 | 1.41523E-05 | 8.88868E-08 | 0 |
| 15 | 0 | 3.87382E-05 | 0 | 0 |
| 20 | 0 | -9.93538E-06 | 2.73987E-07 | -1.76471E-08 |
| 21 | 0 | 2.05111E-07 | 3.94701E-07 | -2.18233E-08 |
| 23 | 0 | 3.14862E-05 | -6.13567E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.62 | mm | 0.0505 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.475 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 35.69 | mm | 0.143 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 100.96 | mm | 0.404 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
