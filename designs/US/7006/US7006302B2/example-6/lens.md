# Zoom lens, 8 elements, 39.3 to 145 mm, f/6 to 13.46

- lens: US7006302B2/example-6
- source: US7006302B2
- example: Example 6, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 145
- f_number: 6 to 13.46
- half_field_deg: 28 to 8.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 39.3 to 145 mm at
f/6 to 13.46, with a half field of 28 to 8.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 6 | 28 | 5 | 12.31 | 8.01 |
| 2 | 75.5 | 9.62 | 15.54 | 12.36 | 6.7 | 24.82 |
| 3 | 145 | 13.46 | 8.34 | 22.27 | 1.2 | 49.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.527 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -25.488 | 0.2 | air |  |
| 3 | 25.352 | 3.07 | 1.497 / 81.54 | element 2 |
| 4 | -53.72 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | -18.8 | 1 | 1.8061 / 40.92 | element 3 |
| 7 | 8.751 | 1.99 | 1.62004 / 36.26 | element 4 |
| 8 | 89.311 | 0.5 | air |  |
| 9 | 10.487 | 2.8 | 1.54814 / 45.79 | element 5 |
| 10 | -38.503 | 0.76 | air |  |
| 11 | -136.104 | 2.07 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -21.007 | d12 | air | asphere |
| 13 | -44.573 | 2.5 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -57.663 | 2.68 | air | asphere |
| 15 | -11.167 | 1.5 | 1.7725 / 49.6 | element 8 |
| 16 | -190.231 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 2.29392E-04 | 5.36754E-06 | 4.12089E-07 | -7.80776E-09 |
| 12 | 0 | 4.39654E-04 | 5.73833E-06 | 4.82773E-07 | -2.32232E-09 |
| 13 | 0 | -4.89087E-05 | -3.99395E-06 | 7.75429E-08 | -3.04718E-10 |
| 14 | 0 | -1.67127E-04 | -3.42909E-06 | 3.93583E-08 | -8.84275E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.0 deg, position 1 | 21.63 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 75.5 | mm | 0.302 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.54 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 145 | mm | 0.58 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.34 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
