# Zoom lens, 11 elements, 5.12 to 8.98 mm, f/3.5 to 3.93

- lens: US7782543B2/example-2
- source: US7782543B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.12 to 8.98
- f_number: 3.5 to 3.93
- half_field_deg: 35.69 to 23.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 5.12 to 8.98 mm at f/3.5
to 3.93, with a half field of 35.69 to 23.35 degrees. The table gives 5 positions.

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
| 1 | 5.12 | 3.5 | 35.69 | 0.75 | 16.78 | 6.47 | 6.34 |
| 2 | 20.92 | 4.56 | 10.49 | 15.61 | 3.93 | 7.75 | 12.79 |
| 3 | 58.56 | 5.51 | 3.79 | 23.99 | 0.67 | 18.76 | 7.75 |
| 4 | 46.77 | 5.14 | 4.74 | 22.79 | 1.21 | 14.97 | 10.3 |
| 5 | 8.98 | 3.93 | 23.35 | 6.22 | 9.63 | 6.62 | 9.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.442 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 30.613 | 4.5 | 1.48749 / 70.2 | element 2 |
| 3 | -145.984 | 0.2 | air |  |
| 4 | 24.934 | 2.8 | 1.69680 / 55.5 | element 3 |
| 5 | 69.079 | d5 | air |  |
| 6 | 55.305 | 1.55 | 1.84862 / 40.0 | element 4, asphere |
| 7 | 5.338 | 3.4 | air | asphere |
| 8 | -12.484 | 0.6 | 1.77250 / 49.6 | element 5 |
| 9 | 54.683 | 0.2 | air |  |
| 10 | 16.904 | 1.5 | 1.92286 / 18.9 | element 6 |
| 11 | -95.759 | d11 | air |  |
| 12 | 9.832 | 1.8 | 1.76753 / 49.3 | element 7, asphere |
| 13 | -125.855 | 1 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 16.189 | 0.7 | 1.94595 / 18.0 | element 8 |
| 16 | 8.072 | 0.58 | air |  |
| 17 | 48.328 | 1.6 | 1.48749 / 70.2 | element 9 |
| 18 | -13.136 | d18 | air |  |
| 19 | 15.762 | 2.5 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -23.313 | 0.6 | 1.84666 / 23.9 | element 11 |
| 21 | -76.868 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 0 | 0 | -2.71167E-08 | 2.91406E-10 |
| 7 | -1.29019 | 9.02395E-04 | 1.36547E-05 | -1.79305E-08 | 0 |
| 12 | -1.65091 | 1.15345E-05 | 4.9035E-06 | -5.77855E-07 | 2.46059E-08 |
| 19 | -8.33205 | 2.53126E-04 | -1.28096E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.34 | mm | 0.01 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 20.92 | mm | 0.0837 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.79 | mm | 0.0132 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.49 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 58.56 | mm | 0.234 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.75 | mm | 0.0293 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.79 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 46.77 | mm | 0.187 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 10.3 | mm | 0.0234 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 4.74 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 8.98 | mm | 0.0359 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 9.24 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 23.35 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, none, 15, 16, 17, 18, 19, 20, 21.
