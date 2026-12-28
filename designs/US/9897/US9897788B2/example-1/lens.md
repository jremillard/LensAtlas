# Zoom lens, 14 elements, 12.4 to 12.49 mm, f/4.12

- lens: US9897788B2/example-1
- source: US9897788B2
- example: Numerical Example 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 12.4 to 12.49
- f_number: 4.12
- half_field_deg: 60.18 to 59.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
optical device". It has 14 elements and 3 aspheric surfaces. The focal length is 12.4 to 12.49 mm at
f/4.12, with a half field of 60.18 to 59.99 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d12 | d18 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 4.12 | 60.18 | 11.98 | 19 | 4.48 | 22.94 | 3.23 | 38.39 |
| 2 | 16.79 | 4.12 | 52.18 | 11.98 | 19 | 4.48 | 9.09 | 2.59 | 47.46 |
| 3 | 21.5 | 4.12 | 45.18 | 11.98 | 19 | 4.48 | 0.5 | 2.52 | 57.21 |
| 4 | 12.49 | 4.12 | 59.99 | 17.52 | 5.46 | 12.48 | 22.94 | 3.23 | 38.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.454 | 2.5 | 1.883 / 40.8 | element 1 |
| 2 | 30.651 | d2 | air |  |
| 3 | 40.238 | 2 | 1.76385 / 48.5 | element 2 |
| 4 | 22.503 | d4 | air | asphere |
| 5 | 40.816 | 2.5 | 1.883 / 40.8 | element 3 |
| 6 | 33.127 | d6 | air | asphere |
| 7 | 51.038 | 1.5 | 1.497 / 81.5 | element 4 |
| 8 | 17.217 | 8.71 | air |  |
| 9 | -44.249 | 1.5 | 1.497 / 81.5 | element 5 |
| 10 | 36.231 | 0.5 | air |  |
| 11 | 31.834 | 4.95 | 1.834 / 37.2 | element 6 |
| 12 | -181.295 | d12 | air |  |
| 13 | infinity | 0 | air |  |
| 14 | 21.63 | 1 | 1.84666 / 23.9 | element 7 |
| 15 | 14.145 | 5.64 | 1.6134 / 44.3 | element 8 |
| 16 | -34.977 | 1.8 | air |  |
| 17 | -28.664 | 1 | 1.7725 / 49.6 | element 9 |
| 18 | 182.134 | d18 | air |  |
| 19 | infinity | 5.63 | air | stop |
| 20 | 37.342 | 1 | 1.91082 / 35.3 | element 10 |
| 21 | 10.591 | 6.27 | 1.72825 / 28.5 | element 11 |
| 22 | 101.844 | 1 | air |  |
| 23 | infinity | 0.5 | air |  |
| 24 | 19.607 | 7.7 | 1.497 / 81.5 | element 12 |
| 25 | -19.134 | 0.5 | air |  |
| 26 | -31.474 | 1 | 1.834 / 37.2 | element 13, asphere |
| 27 | 15.685 | 5.92 | 1.497 / 81.5 | element 14 |
| 28 | -26.032 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.811999 | -5.33236E-06 | -1.54255E-08 | 5.34143E-11 | -9.97157E-14 | 9.05261E-17 | -3.32091E-20 |
| 6 | 0.254156 | 7.12178E-06 | -1.59282E-08 | 1.62261E-11 | -2.78597E-15 | -1.52035E-17 | 0 |
| 26 | 9.02795 | 2.22817E-05 | 3.81811E-08 | 8.05195E-09 | -1.05E-10 | 8.79476E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.39 | mm | 0.154 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 60.18 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 16.79 | mm | 0.0672 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.46 | mm | 0.19 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 52.18 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 21.5 | mm | 0.086 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.21 | mm | 0.229 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 45.18 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 12.49 | mm | 0.05 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 38.39 | mm | 0.154 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 59.99 deg, position 4 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_4` (calculated 18.3773): the printed height is that without distortion.
