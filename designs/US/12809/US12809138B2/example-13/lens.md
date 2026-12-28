# Zoom lens, 10 elements, 14.42 to 29.1 mm, f/4.1 to 6.28

- lens: US12809138B2/example-13
- source: US12809138B2
- example: Numerical Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.42 to 29.1
- f_number: 4.1 to 6.28
- half_field_deg: 43.44 to 25.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus having
the same". It has 10 elements and 4 aspheric surfaces. The focal length is 14.42 to 29.1 mm at f/4.1
to 6.28, with a half field of 43.44 to 25.15 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 14.42 | 4.1 | 43.44 | 16.17 | 2.79 | 3.84 |
| 2 | 20.24 | 5.06 | 34.01 | 8.48 | 0.79 | 13.52 |
| 3 | 29.1 | 6.28 | 25.15 | 0.8 | 2.42 | 19.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.545 | 1.3 | 1.72916 / 54.7 | element 1 |
| 2 | 11.33 | 4.19 | air |  |
| 3 | 62.888 | 1.81 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 20.219 | 0.8 | air | asphere |
| 5 | 24.916 | 2.72 | 1.90043 / 37.4 | element 3 |
| 6 | -390.408 | 2.23 | air |  |
| 7 | -25.898 | 1.02 | 1.43875 / 94.7 | element 4 |
| 8 | -47.695 | d8 | air |  |
| 9 | 18.212 | 1.4 | 1.6968 / 55.5 | element 5 |
| 10 | 63.288 | 2.25 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 11.731 | 2.68 | 1.53775 / 74.7 | element 6 |
| 13 | -13.536 | 0.17 | air |  |
| 14 | -12.668 | 1.5 | 1.57099 / 50.8 | element 7 |
| 15 | 6.966 | 0.63 | air |  |
| 16 | 8.05 | 3.16 | 1.43875 / 94.7 | element 8 |
| 17 | -26.152 | d17 | air |  |
| 18 | -12.552 | 1.5 | 1.5311 / 55.9 | element 9, asphere |
| 19 | -21.575 | d19 | air | asphere |
| 20 | -28.27 | 2.55 | 1.497 / 81.5 | element 10 |
| 21 | -19.416 | 16.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.14002E-04 | 1.79201E-06 | -9.57523E-09 |
| 4 | 0 | -1.76654E-04 | 1.8962E-06 | -1.42839E-08 |
| 18 | 0 | 9.49757E-04 | 5.59399E-06 | -2.76077E-07 |
| 19 | 0 | 8.99649E-04 | 3.06165E-06 | -1.04329E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.42 | mm | 0.0577 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.1 | mm | 0.0644 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.44 deg, position 1 | 11.46 | mm | 0.229 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 20.24 | mm | 0.081 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.1 | mm | 0.0644 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.1 | mm | 0.0644 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
