# Zoom lens, 12 elements, 4.394 to 20.876 mm, f/1.65 to 3.52

- lens: US10114201B2/example-4
- source: US10114201B2
- example: Practical Example 4, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.394 to 20.876
- f_number: 1.65 to 3.52
- half_field_deg: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, image capturing device". It has 12 elements and 6 aspheric surfaces. The focal length is
4.394 to 20.876 mm at f/1.65 to 3.52, with a half field of 4.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.3944 | 1.65317 | 4.5 | 28.6063 | 2.1062 | 3.8982 | 5.895704 |
| 2 | 9.8343 | 2.26123 | 4.5 | 9.3052 | 6.1302 | 8.8682 | 5.895605 |
| 3 | 20.8758 | 3.51569 | 4.5 | 2.0012 | 9.6858 | 23.0109 | 5.895137 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.8367 | 1.5975 | 1.83481 / 42.7 | element 1 |
| 2 | 11.5917 | 3.1178 | air |  |
| 3 | 14.5977 | 1.9973 | 1.5436 / 56 | element 2, asphere |
| 4 | 9.9994 | 7.6506 | air | asphere |
| 5 | -20.1457 | 0.9 | 1.48749 / 70.4 | element 3 |
| 6 | 19.9166 | 3.9906 | 1.92286 / 20.9 | element 4 |
| 7 | -103.7607 | 1.7986 | air |  |
| 8 | -21.3108 | 0.9 | 1.90366 / 31.3 | element 5 |
| 9 | -53.3747 | d9 | air |  |
| 10 | infinity | 1.0046 | air | stop |
| 11 | 14.8911 | 4.1047 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -51.1938 | 3.1595 | air | asphere |
| 13 | 32.0605 | 0.697 | 1.90366 / 31.3 | element 7 |
| 14 | 11.6867 | 5.2912 | 1.497 / 81.6 | element 8 |
| 15 | -21.7365 | 0.1975 | air |  |
| 16 | 25.9176 | 0.7079 | 1.7725 / 49.6 | element 9 |
| 17 | 9.8562 | 4.0346 | 1.59282 / 68.6 | element 10 |
| 18 | -378.0472 | d18 | air |  |
| 19 | 18.2519 | 0.7264 | 1.68893 / 31.1 | element 11, asphere |
| 20 | 8.1803 | d20 | air | asphere |
| 21 | 35.419 | 2.2182 | 1.84666 / 23.8 | element 12 |
| 22 | -37.1385 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.12133E-06 | -1.92992E-07 | 4.91765E-09 | -1.66777E-11 | 5.53319E-14 | -8.76679E-16 |
| 4 | -0.111833 | -2.81504E-05 | -5.72615E-07 | 9.57864E-10 | 1.67073E-10 | -2.15488E-12 | 9.03303E-16 |
| 11 | 0 | -3.86172E-05 | 1.43505E-08 | 1.16467E-09 | -2.40201E-11 | 0 | 0 |
| 12 | 0 | 5.56813E-05 | -3.23578E-08 | 1.71435E-09 | -3.19269E-11 | 3.0929E-14 | 0 |
| 19 | 0 | -1.74893E-03 | 6.58093E-05 | -1.52022E-06 | 1.56548E-08 | 0 | 0 |
| 20 | 0 | -2.04922E-03 | 7.30612E-05 | -1.86315E-06 | 2.02222E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3944 | mm | 0.0176 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.89584 | mm | 0.0236 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 4.5 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 9.8343 | mm | 0.0393 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.89584 | mm | 0.0236 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 20.8758 | mm | 0.0835 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.89584 | mm | 0.0236 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 0.345113). The patent means something else, or the number was misread.
