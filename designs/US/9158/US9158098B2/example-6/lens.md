# Zoom lens, 12 elements, 4.55 to 174.87 mm, f/3.88 to 6.4

- lens: US9158098B2/example-6
- source: US9158098B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 174.87
- f_number: 3.88 to 6.4
- half_field_deg: 42.4 to 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and zoom lens used in
image pickup apparatus". It has 12 elements and 8 aspheric surfaces. The focal length is 4.55 to
174.87 mm at f/3.88 to 6.4, with a half field of 42.4 to 1.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.88 | 42.4 | 0.44 | 17.47 | 0.8 | 3.17 | 8.57 |
| 2 | 28.21 | 5 | 8 | 19.92 | 6.7 | 14.91 | 4.08 | 4.33 |
| 3 | 174.87 | 6.4 | 1.35 | 29.43 | 0.5 | 8.99 | 26.23 | 1.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.944 | 1 | 1.91082 / 35.25 | element 1 |
| 2 | 36.94 | 0.1 | air |  |
| 3 | 38.129 | 3.37 | 1.497 / 81.54 | element 2 |
| 4 | -2000 | 0.1 | air |  |
| 5 | 36.915 | 3.38 | 1.43875 / 94.93 | element 3 |
| 6 | 525.263 | 0.1 | air |  |
| 7 | 29.122 | 3.3 | 1.43875 / 94.93 | element 4 |
| 8 | 139.806 | d8 | air |  |
| 9 | -28.378 | 0.43 | 1.864 / 40.58 | element 5, asphere |
| 10 | 8.375 | 2.11 | air | asphere |
| 11 | -9.529 | 0.45 | 1.72916 / 54.68 | element 6 |
| 12 | 17.272 | 0.57 | air |  |
| 13 | 21.139 | 1.45 | 1.94595 / 17.98 | element 7 |
| 14 | -37.154 | d14 | air |  |
| 15 | infinity | 0.66 | air | stop |
| 16 | 7.26 | 2.85 | 1.58313 / 59.46 | element 8, asphere |
| 17 | -20.028 | 1.05 | air | asphere |
| 18 | 59.13 | 1 | 1.91082 / 35.25 | element 9 |
| 19 | 5.387 | 3.1 | 1.48749 / 70.23 | element 10 |
| 20 | -12.788 | d20 | air | asphere |
| 21 | 66.179 | 0.76 | 1.497 / 81.54 | element 11 |
| 22 | 11.681 | d22 | air | asphere |
| 23 | 25.83 | 1.94 | 1.4971 / 81.56 | element 12, asphere |
| 24 | -14.918 | d24 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 5.33768E-04 | -4.52696E-06 | -7.0637E-08 | 2.17837E-09 |
| 10 | 0 | 3.65845E-04 | 9.26416E-06 | -4.97531E-07 | 3.59183E-08 |
| 16 | 0 | -3.15331E-04 | -2.12781E-06 | -2.36001E-07 | 1.25714E-08 |
| 17 | 0 | 2.81533E-04 | -8.19928E-06 | 2.16359E-07 | 7.26872E-09 |
| 20 | 0 | -1.88851E-04 | 4.57536E-06 | -7.26281E-07 | -4.6229E-09 |
| 22 | 0 | -1.22024E-05 | 2.537E-06 | 1.88302E-07 | -1.39628E-08 |
| 23 | 0 | -2.90471E-04 | 1.30652E-05 | -1.37328E-07 | 1.30885E-09 |
| 24 | 0 | -9.84317E-05 | 8.99929E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.4 deg, position 1 | 3.53 | mm | 0.0706 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 28.21 | mm | 0.113 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 174.87 | mm | 0.699 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
