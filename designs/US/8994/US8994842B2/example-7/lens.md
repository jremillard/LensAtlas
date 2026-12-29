# Zoom lens, 7 elements, 14.28 to 41.16 mm, f/3.57 to 5.75

- lens: US8994842B2/example-7
- source: US8994842B2
- example: Example 7, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.16
- f_number: 3.57 to 5.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 4 aspheric surfaces. The focal length is 14.28 to 41.16 mm at
f/3.57 to 5.75. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 11.15.
- Image plane at the printed distance, the last thickness.

| position | focal length | image height | F-number | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 14.28 | 10.07 | 3.57 | 29.13 | 4.7 | 19.29 |
| 2 | 24.24 | 11.15 | 4.5 | 12.16 | 2.82 | 33.49 |
| 3 | 41.16 | 11.15 | 5.75 | 1.49 | 1.77 | 54.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.716 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 12.994 | 3.48 | air |  |
| 3 | 15 | 2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 9.962 | 5.09 | air | asphere |
| 5 | 25.859 | 2.41 | 1.84666 / 23.78 | element 3 |
| 6 | 58.616 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 13.134 | 4.42 | 1.51742 / 52.43 | element 4 |
| 9 | -39.703 | 2.93 | air |  |
| 10 | -18.897 | 1 | 1.80518 / 25.42 | element 5 |
| 11 | 540.572 | 7.83 | air |  |
| 12 | 17.196 | 3.47 | 1.497 / 81.61 | element 6, asphere |
| 13 | -32.702 | d13 | air | asphere |
| 14 | 1181.654 | 1.2 | 1.7725 / 49.6 | element 7 |
| 15 | 41.991 | d15 | air |  |
| 16 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.11364E-04 | 8.1306E-07 | -2.24802E-09 |
| 4 | -0.898 | -2.51039E-04 | 1.13086E-06 | -3.96041E-09 |
| 12 | 0 | -7.69683E-06 | 4.56052E-07 | -1.10023E-09 |
| 13 | 0 | 1.09613E-04 | 5.93303E-07 | -6.97149E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 41.16 | mm | 0.165 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 10.07 mm at position 1: no field angle is given for it.
- Image height 11.15 mm at position 2: no field angle is given for it.
- Image height 11.15 mm at position 3: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the text prints these heights.
