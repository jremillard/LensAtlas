# Zoom lens, 7 elements, 6.212 to 18.598 mm, f/2.88 to 5.9

- lens: US8203799B2/example-18
- source: US8203799B2
- example: Example 18, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.212 to 18.598
- f_number: 2.88 to 5.9
- half_field_deg: 35 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 7 elements and 8 aspheric surfaces.
The focal length is 6.212 to 18.598 mm at f/2.88 to 5.9, with a half field of 35 to 12 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.2118 | 2.8769 | 35 | 1.18137 | 10.73328 | 1.4838 | 5.97977 |
| 2 | 10.7286 | 4.0588 | 20.4 | 2.58778 | 4.43577 | 8.38483 | 3.96908 |
| 3 | 18.5975 | 5.9 | 12 | 1 | 0.3 | 16.0826 | 1.99542 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.1968 | 0.8 | 1.801 / 34.97 | element 1 |
| 2 | 13.1051 | 2.2 | air |  |
| 3 | infinity | 7 | 1.90366 / 31.31 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 18.2265 | 2 | 1.572 / 33.8 | element 2 |
| 6 | 515.9359 | d6 | air |  |
| 7 | -24.3306 | 0.7 | 1.53071 / 55.69 | element 3, asphere |
| 8 | 12.1202 | 0.6 | 1.63387 / 23.38 | element 4, asphere |
| 9 | 22.3712 | d9 | air | asphere |
| 10 | 4.9623 | 1.2 | 1.7859 / 44.2 | element 5, asphere |
| 11 | -91.4478 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | air | stop |
| 13 | 5.3649 | 1.2 | 2.10223 / 16.77 | element 6, asphere |
| 14 | 2.9524 | d14 | air | asphere |
| 15 | 412.8154 | 2.1 | 1.7432 / 49.34 | element 7 |
| 16 | -16.1981 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.39108 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1 | -3.1727E-04 | 1.8871E-05 | -1.0746E-07 | 0 |
| 8 | 1.3434 | -9.2204E-04 | 3.232E-05 | 2.5207E-06 | -8.7542E-08 |
| 9 | -1.2776 | -5.143E-04 | 3.7208E-05 | -6.3364E-08 | 0 |
| 10 | -1.8025 | 3.9235E-04 | -1.1264E-04 | -6.7804E-06 | 0 |
| 11 | -1 | -1.4207E-03 | -1.0773E-05 | -2.4151E-06 | 0 |
| 13 | -0.3324 | -3.2536E-04 | 4.6645E-05 | 1.4331E-05 | 0 |
| 14 | -0.8736 | 4.163E-03 | 1.4286E-04 | 3.5255E-05 | 0 |
| 16 | -0.9768 | -2.4685E-04 | 8.1195E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2118 | mm | 0.0248 | printed | TABLE-US-00018 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.39108 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.0 deg, position 1 | 3.82 | mm | 0.0764 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 10.7286 | mm | 0.0429 | printed | TABLE-US-00018 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.38954 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.4 deg, position 2 | 3.82 | mm | 0.0764 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 18.5975 | mm | 0.0744 | printed | TABLE-US-00018 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39144 | mm | 0.0093 | printed | TABLE-US-00018 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.0 deg, position 3 | 3.82 | mm | 0.0764 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
