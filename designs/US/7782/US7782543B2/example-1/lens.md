# Zoom lens, 11 elements, 5.11 to 7.52 mm, f/3.39 to 3.87

- lens: US7782543B2/example-1
- source: US7782543B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.11 to 7.52
- f_number: 3.39 to 3.87
- half_field_deg: 37.18 to 27.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 5.11 to 7.52 mm at f/3.39
to 3.87, with a half field of 37.18 to 27.28 degrees. The table gives 5 positions.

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
| 1 | 5.11 | 3.39 | 37.18 | 0.7 | 14.38 | 2.75 | 8.17 |
| 2 | 19.63 | 4.6 | 11.17 | 12.62 | 2.43 | 6.35 | 13.23 |
| 3 | 52.65 | 5.84 | 4.21 | 20.31 | 1.2 | 19.59 | 4.84 |
| 4 | 41.09 | 5.15 | 5.39 | 19.25 | 1 | 14.68 | 8.9 |
| 5 | 7.52 | 3.87 | 27.28 | 2.04 | 8.52 | 3.9 | 10.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.562 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 24.861 | 4.2 | 1.48749 / 70.2 | element 2 |
| 3 | -322.030 | 0.2 | air |  |
| 4 | 22.336 | 2.8 | 1.77250 / 49.6 | element 3 |
| 5 | 70.138 | d5 | air |  |
| 6 | 220.348 | 1.1 | 1.85960 / 40.4 | element 4, asphere |
| 7 | 5.055 | 3.6 | air | asphere |
| 8 | -11.343 | 0.65 | 1.58313 / 59.4 | element 5 |
| 9 | 259.998 | 0.2 | air |  |
| 10 | 18.720 | 1.6 | 1.92286 / 18.9 | element 6 |
| 11 | -103.908 | d11 | air |  |
| 12 | 8.606 | 2 | 1.68540 / 52.3 | element 7, asphere |
| 13 | -88.984 | 1.3 | air |  |
| 14 | infinity | 1.91 | air | stop |
| 15 | 20.814 | 0.7 | 1.92286 / 18.9 | element 8 |
| 16 | 7.381 | 0.5 | air |  |
| 17 | 17.325 | 1.6 | 1.51742 / 52.4 | element 9 |
| 18 | -17.325 | d18 | air |  |
| 19 | 16.501 | 2.1 | 1.68540 / 52.3 | element 10, asphere |
| 20 | -34.252 | 0.65 | 1.92286 / 18.9 | element 11 |
| 21 | -101.656 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -4368.17 | 7.84461E-05 | -1.11803E-06 | 4.37742E-09 | 0 |
| 7 | -0.753573 | 3.38148E-04 | 1.09789E-05 | 5.57043E-08 | 0 |
| 12 | 3.10477 | -8.34539E-04 | -3.11372E-05 | 1.83787E-06 | -2.66664E-07 |
| 19 | 5.97792 | -1.62077E-04 | -2.19872E-08 | -1.2432E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.17 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 19.63 | mm | 0.0785 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.23 | mm | 0.00981 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.17 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 52.65 | mm | 0.211 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.84 | mm | 0.0263 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.21 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 41.09 | mm | 0.164 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 8.9 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 5.39 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 7.52 | mm | 0.0301 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 10.12 | mm | 0.00731 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 27.28 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, none, 15, 16, 17, 18, 19, 20, 21.
