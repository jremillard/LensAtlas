# Zoom lens, 9 elements, 6.007 to 14.498 mm, f/2.84 to 4.31

- lens: US7177094B2/example-8
- source: US7177094B2
- example: Example 8, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.007 to 14.498
- f_number: 2.84 to 4.31
- half_field_deg: 32.7 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 6.007 to 14.498 mm at
f/2.84 to 4.31, with a half field of 32.7 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 6.00723 | 2.8379 | 32.7 | 13.98735 | 1.39974 | 7.26137 |
| 2 | 9.32846 | 3.5413 | 21.5 | 7.36539 | 9.60703 | 5.6911 |
| 3 | 14.49784 | 4.3096 | 13.9 | 1.49963 | 5.93291 | 15.21593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.1761 | 1.2 | 1.7859 / 44.2 | element 1 |
| 2 | 8.5695 | 2.9 | air | asphere |
| 3 | infinity | 12.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | -46.5888 | 0.9 | 1.58267 / 46.42 | element 2 |
| 6 | 10.3343 | 1.9 | 1.84666 / 23.78 | element 3 |
| 7 | 26.0699 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 6.0465 | 2.5 | 1.7432 / 49.34 | element 4, asphere |
| 10 | 13 | 0.7 | 1.84666 / 23.78 | element 5 |
| 11 | 5.63 | 0.8 | air |  |
| 12 | 15.1088 | 1.5 | 1.72916 / 54.68 | element 6 |
| 13 | -28.7654 | d13 | air |  |
| 14 | 12.4863 | 1.4 | 1.48749 / 70.23 | element 7 |
| 15 | 17.7361 | d15 | air |  |
| 16 | 24.3278 | 2.1 | 1.7432 / 49.34 | element 8, asphere |
| 17 | -12 | 0.8 | 1.78472 / 25.68 | element 9 |
| 18 | -75.9792 | 0.66 | air |  |
| 19 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.716E-05 | -7.1255E-07 | -6.5873E-09 |
| 9 | 0 | -2.1357E-04 | -2.1714E-06 | -1.6484E-07 |
| 16 | 0 | -1.4451E-04 | 1.3508E-06 | -6.3819E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.00723 | mm | 0.024 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.7 deg, position 1 | 3.65 | mm | 0.073 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 9.32846 | mm | 0.0373 | printed | TABLE-US-00015 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.5 deg, position 2 | 3.65 | mm | 0.073 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 14.49784 | mm | 0.058 | printed | TABLE-US-00015 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.9 deg, position 3 | 3.65 | mm | 0.073 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
