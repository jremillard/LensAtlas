# Zoom lens, 17 elements, 24.72 to 101.89 mm, f/4.12

- lens: US10353171B2/example-1
- source: US10353171B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 101.89
- f_number: 4.12
- half_field_deg: 41.19 to 11.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including same". It has 17 elements and 5 aspheric surfaces. The focal length is 24.72 to 101.89 mm
at f/4.12, with a half field of 41.19 to 11.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d24 | d26 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 41.19 | 0.7 | 24.2 | 1.58 | 12.56 | 0.78 | 13.52 |
| 2 | 57.08 | 4.12 | 20.76 | 18.51 | 9.43 | 2.26 | 11.89 | 12.42 | 18.44 |
| 3 | 101.89 | 4.12 | 11.99 | 35.81 | 2.38 | 0.96 | 13.18 | 13.3 | 26.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 360.812 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 102.577 | 6.64 | 1.72916 / 54.7 | element 2 |
| 3 | -772.618 | 0.15 | air |  |
| 4 | 54.305 | 6.51 | 1.72916 / 54.7 | element 3 |
| 5 | 145.05 | d5 | air |  |
| 6 | 195.122 | 1.8 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 15.928 | 10.58 | air |  |
| 8 | -25.14 | 0.9 | 1.497 / 81.5 | element 5 |
| 9 | -208.718 | 0.15 | air |  |
| 10 | 47.367 | 2.32 | 1.89286 / 20.4 | element 6 |
| 11 | 190.24 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 18.368 | 0.8 | 1.883 / 40.8 | element 7 |
| 14 | 13.125 | 7.95 | 1.58313 / 59.4 | element 8 |
| 15 | -57.788 | 0.99 | air | asphere |
| 16 | -87.965 | 0.8 | 1.762 / 40.1 | element 9 |
| 17 | 16.252 | 3.22 | 2.00069 / 25.5 | element 10 |
| 18 | 34.593 | 1.4 | air |  |
| 19 | 15.903 | 0.8 | 2.001 / 29.1 | element 11 |
| 20 | 11.311 | 6.81 | 1.53775 / 74.7 | element 12 |
| 21 | 6552.763 | 0.15 | air |  |
| 22 | 39.79 | 0.8 | 1.85478 / 24.8 | element 13 |
| 23 | 19.824 | 4.52 | 1.58313 / 59.4 | element 14 |
| 24 | -36.018 | d24 | air | asphere |
| 25 | 64.857 | 0.8 | 1.5725 / 57.7 | element 15 |
| 26 | 16.869 | d26 | air |  |
| 27 | -20.265 | 1.5 | 1.58313 / 59.4 | element 16, asphere |
| 28 | -77.916 | d28 | air | asphere |
| 29 | -98.804 | 5.29 | 1.883 / 40.8 | element 17 |
| 30 | -34.131 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 7.28875E-06 | -2.03079E-08 | 6.78458E-11 | -1.61143E-13 | 1.59482E-16 |
| 15 | 0 | 2.25823E-05 | -4.01819E-08 | -1.92298E-10 | 3.85842E-13 | 0 |
| 24 | 0 | 4.03627E-05 | 2.28646E-08 | 1.7353E-10 | -8.03393E-12 | 0 |
| 27 | 0 | -9.10759E-06 | -3.96094E-07 | 1.03168E-09 | 4.30404E-12 | -1.28909E-13 |
| 28 | 0 | -1.2322E-05 | -2.8815E-07 | 2.01026E-09 | -1.0118E-11 | 1.58725E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.52 | mm | 0.0541 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.19 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 57.08 | mm | 0.228 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.44 | mm | 0.0738 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.76 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 101.89 | mm | 0.408 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.9 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.99 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.7796), `ih_2` (calculated 22.4566), `ih_3` (calculated
  22.4917): the printed height is that without distortion.
