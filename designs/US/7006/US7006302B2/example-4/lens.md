# Zoom lens, 8 elements, 39.3 to 144.897 mm, f/6.21 to 13.22

- lens: US7006302B2/example-4
- source: US7006302B2
- example: Example 4, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 144.897
- f_number: 6.21 to 13.22
- half_field_deg: 28.01 to 8.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 39.3 to 144.897 mm
at f/6.21 to 13.22, with a half field of 28.01 to 8.4 degrees. The table gives 3 positions.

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
| 1 | 39.3 | 6.21 | 28.01 | 3.97 | 10.29 | 8 |
| 2 | 75.499 | 9.14 | 15.594 | 10.46 | 5.26 | 24.74 |
| 3 | 144.897 | 13.22 | 8.4 | 17.45 | 1.2 | 52.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.735 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -29.696 | 0.2 | air |  |
| 3 | 20.526 | 2.86 | 1.497 / 81.54 | element 2 |
| 4 | -160.87 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | -39.947 | 1.5 | 1.847 / 24 | element 3 |
| 7 | 90.66 | 0.85 | air |  |
| 8 | 21.49 | 3.21 | 1.62465 / 35.27 | element 4 |
| 9 | -7.035 | 1.3 | 1.788 / 47.4 | element 5 |
| 10 | 58.357 | 0.3 | air |  |
| 11 | 31.58 | 4.09 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -12.658 | d12 | air | asphere |
| 13 | -73.554 | 3.3 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -140.034 | 2.65 | air | asphere |
| 15 | -11 | 1.5 | 1.7725 / 49.6 | element 8 |
| 16 | -376.267 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 9.61776E-05 | 1.23651E-06 | 2.19185E-07 | -2.80117E-09 |
| 12 | 0 | 1.33994E-04 | 2.56838E-06 | 3.23412E-08 | 2.45567E-09 |
| 13 | 0 | -1.39757E-04 | -9.84806E-07 | 2.88374E-08 | -1.20626E-10 |
| 14 | 0 | -2.86007E-04 | -6.72151E-07 | 7.73451E-09 | -6.20535E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.01 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 75.499 | mm | 0.302 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.594 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 144.897 | mm | 0.58 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.4 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
