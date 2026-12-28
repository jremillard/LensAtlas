# Zoom lens, 18 elements, 16.52 to 48.35 mm, f/2.9

- lens: US10095011B2/table-1
- source: US10095011B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.52 to 48.35
- f_number: 2.9
- half_field_deg: 41.8 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 18 elements
and 2 aspheric surfaces. The focal length is 16.52 to 48.35 mm at f/2.9, with a half field of 41.8
to 16.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.52 | 2.9 | 41.8 | 2.626 | 17.997 | 7.37 | 37.297359 |
| 2 | 28.36 | 2.9 | 26.7 | 15.765 | 7.398 | 3.129 | 49.961231 |
| 3 | 48.35 | 2.9 | 16.3 | 29.757 | 1.1 | 0.854 | 64.367439 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 248.342 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 95.44 | 4.542 | 1.7725 / 49.6 | element 2 |
| 3 | 499.141 | 0.15 | air |  |
| 4 | 54.444 | 4.584 | 1.7725 / 49.6 | element 3 |
| 5 | 123.687 | d5 | air |  |
| 6 | 96.321 | 0.2 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 55.321 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 15.77 | 9.661 | air |  |
| 9 | -45.755 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 61.022 | 0.658 | air |  |
| 11 | 47.797 | 4.447 | 1.65412 / 39.7 | element 7 |
| 12 | -34.77 | 1.914 | air |  |
| 13 | -18.669 | 0.9 | 1.72916 / 54.7 | element 8 |
| 14 | 62.955 | 3.285 | 1.84666 / 23.8 | element 9 |
| 15 | -50.625 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 48.041 | 4.569 | 1.804 / 46.6 | element 10 |
| 18 | -61.324 | 0.2 | air |  |
| 19 | 41.565 | 3.351 | 1.497 / 81.6 | element 11 |
| 20 | 358.984 | 2.34 | air |  |
| 21 | -41.141 | 1.2 | 1.883 / 40.8 | element 12 |
| 22 | 114.231 | d22 | air |  |
| 23 | 36.124 | 5.12 | 1.497 / 81.6 | element 13 |
| 24 | -44.979 | 2.737 | air |  |
| 25 | 9318.559 | 2.179 | 1.84666 / 23.8 | element 14 |
| 26 | 85.561 | 0.5 | 1.52972 / 42.7 | element 15 |
| 27 | -694.915 | 1.882 | air | asphere |
| 28 | -61.581 | 0.9 | 1.90366 / 31.3 | element 16 |
| 29 | 40.782 | 5.9 | 1.497 / 81.6 | element 17 |
| 30 | -41.987 | 1 | air |  |
| 31 | 1027.636 | 4.906 | 1.744 / 44.8 | element 18 |
| 32 | -36.676 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.893E-05 | -2.609E-08 | 7.632E-11 | -1.299E-13 | 3.14E-16 |
| 27 | 0 | 2.537E-05 | -2.027E-09 | 5.038E-11 | -5.617E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.52 | mm | 0.0661 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.3 | mm | 0.149 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.8 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 28.36 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.96 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.7 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.35 | mm | 0.193 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.37 | mm | 0.257 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.3 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
