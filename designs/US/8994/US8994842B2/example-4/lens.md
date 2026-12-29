# Zoom lens, 11 elements, 12.24 to 49 mm, f/3.7 to 6.5

- lens: US8994842B2/example-4
- source: US8994842B2
- example: Example 4, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 49
- f_number: 3.7 to 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 6 aspheric surfaces. The focal length is 12.24 to 49 mm at f/3.7
to 6.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 11.15.
- Image plane at the printed distance, the last thickness.

| position | focal length | image height | F-number | d6 | d8 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 10.07 | 3.7 | 6.99 | 29.3 | 3.35 | 6.2 |
| 2 | 24.42 | 11.15 | 5.3 | 8.57 | 12.48 | 7.05 | 17.74 |
| 3 | 49 | 11.15 | 6.5 | 5.15 | 1.56 | 17.91 | 21.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.822 | 1.38 | 1.788 / 47.37 | element 1 |
| 2 | 18.113 | 6.27 | air |  |
| 3 | 124.952 | 1.93 | 1.58253 / 59.32 | element 2, asphere |
| 4 | 15.295 | 3.4 | air | asphere |
| 5 | 26.854 | 4.32 | 1.84666 / 23.78 | element 3 |
| 6 | 361.404 | d6 | air |  |
| 7 | -20.594 | 1.17 | 1.741 / 52.64 | element 4 |
| 8 | -64.766 | d8 | air |  |
| 9 | 15.09 | 3.68 | 1.58253 / 59.32 | element 5, asphere |
| 10 | -28.524 | 1.35 | air | asphere |
| 11 | infinity | 1.86 | air | stop |
| 12 | 83.748 | 1 | 1.91082 / 35.25 | element 6 |
| 13 | 11.894 | 0.01 | 1.56384 / 60.67 | element 7 |
| 14 | 11.894 | 6.13 | 1.497 / 81.54 | element 8 |
| 15 | -18.506 | d15 | air |  |
| 16 | -129.642 | 1 | 1.7725 / 49.6 | element 9 |
| 17 | 18.256 | 1.57 | air |  |
| 18 | 25.188 | 2.33 | 1.58313 / 59.38 | element 10, asphere |
| 19 | 31.337 | d19 | air | asphere |
| 20 | -92.656 | 2.48 | 1.7552 / 27.51 | element 11 |
| 21 | -26.208 | 11.92 | air |  |
| 22 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -2.038 | 1.51388E-05 | -2.36861E-07 | 5.43905E-10 | 3.17027E-12 | -1.0979E-14 |
| 4 | -1.362 | 1.64903E-05 | -2.47947E-07 | -1.45199E-09 | 2.34758E-11 | -7.1366E-14 |
| 9 | -0.03 | -4.07867E-05 | 9.73835E-08 | -7.60311E-10 | -7.55574E-12 | 0 |
| 10 | 0.105 | 6.16363E-05 | 1.23753E-08 | -6.60232E-10 | -5.26748E-12 | 0 |
| 18 | -1.298 | 3.4234E-04 | -7.03374E-06 | 1.43298E-07 | -1.25738E-09 | 0 |
| 19 | 2.157 | 3.61155E-04 | -6.18631E-06 | 1.21453E-07 | -1.07047E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 24.42 | mm | 0.0977 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | TABLE-US-00006 or the text next to it |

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
