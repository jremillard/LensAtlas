# Zoom lens, 12 elements, 5.11 to 7.44 mm, f/3.39 to 3.89

- lens: US7782543B2/example-4
- source: US7782543B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.11 to 7.44
- f_number: 3.39 to 3.89
- half_field_deg: 37.2 to 27.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 5.11 to 7.44 mm at f/3.39
to 3.89, with a half field of 37.2 to 27.51 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.11 | 3.39 | 37.2 | 0.7 | 13.83 | 1.81 | 2.53 |
| 2 | 19.8 | 4.66 | 11.07 | 12.17 | 2.31 | 4.82 | 8.57 |
| 3 | 52.65 | 5.14 | 4.21 | 20.41 | 0.51 | 15.79 | 1.55 |
| 4 | 41.71 | 4.83 | 5.31 | 19.15 | 0.5 | 11.83 | 4.94 |
| 5 | 7.44 | 3.89 | 27.51 | 1.78 | 8.32 | 2.82 | 4.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.493 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 24.370 | 4.2 | 1.48749 / 70.2 | element 2 |
| 3 | -261.849 | 0.2 | air |  |
| 4 | 22.346 | 2.8 | 1.77250 / 49.6 | element 3 |
| 5 | 72.489 | d5 | air |  |
| 6 | 179.521 | 1.2 | 1.85960 / 40.4 | element 4, asphere |
| 7 | 5.066 | 3.6 | air | asphere |
| 8 | -10.829 | 0.65 | 1.58313 / 59.4 | element 5 |
| 9 | 102.210 | 0.2 | air |  |
| 10 | 18.849 | 1.6 | 1.92286 / 18.9 | element 6 |
| 11 | -88.665 | d11 | air |  |
| 12 | 8.613 | 2 | 1.68540 / 52.3 | element 7, asphere |
| 13 | -88.984 | 1.3 | air |  |
| 14 | infinity | 1.9 | air | stop |
| 15 | 19.090 | 0.7 | 1.92286 / 18.9 | element 8 |
| 16 | 7.413 | 0.5 | air |  |
| 17 | 20.593 | 1.6 | 1.51742 / 52.4 | element 9 |
| 18 | -20.593 | d18 | air |  |
| 19 | 16.542 | 2.1 | 1.68540 / 52.3 | element 10, asphere |
| 20 | -26.247 | 0.65 | 1.92286 / 18.9 | element 11 |
| 21 | -66.702 | d21 | air |  |
| 22 | -124.575 | 1.3 | 1.51633 / 64.1 | element 12 |
| 23 | -54.482 | 5.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -2607.99 | 8.89173E-05 | -1.21653E-06 | 4.09157E-09 | 0 |
| 7 | -0.660842 | 2.9879E-04 | 1.11252E-05 | 1.10444E-07 | 0 |
| 12 | 3.13668 | -8.35642E-04 | -3.0892E-05 | 1.76517E-06 | -2.66664E-07 |
| 19 | 5.3639 | -1.54107E-04 | 6.45448E-08 | -9.79706E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.71 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 19.8 | mm | 0.0792 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.71 | mm | 0.0099 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.07 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 52.65 | mm | 0.211 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.71 | mm | 0.0263 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.21 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 41.71 | mm | 0.167 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 5.71 | mm | 0.0209 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 5.31 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 7.44 | mm | 0.0298 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 5.71 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 27.51 deg, position 5 | 3.88 | mm | 0.0817 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, none, 15, 16, 17, 18, 19, 20, 21, 22, 23.
