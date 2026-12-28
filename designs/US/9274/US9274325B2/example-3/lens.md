# Zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45

- lens: US9274325B2/example-3
- source: US9274325B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 195
- f_number: 4.5 to 6.45
- half_field_deg: 13.57 to 4.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device provided
with the same". It has 17 elements and 2 aspheric surfaces. The focal length is 56.6 to 195 mm at
f/4.5 to 6.45, with a half field of 13.57 to 4.01 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d26 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 56.6 | 4.5 | 13.57 | 1.3 | 15.76 | 6.28 | 22 |
| 2 | 135.79 | 5.85 | 5.74 | 27.24 | 5.73 | 13.51 | 30.48 |
| 3 | 195 | 6.45 | 4.01 | 35.25 | 0.8 | 13.3 | 37.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.288 | 2.72 | 1.48749 / 70.2 | element 1 |
| 2 | 153.997 | 0.2 | air |  |
| 3 | 72.655 | 1.5 | 1.8061 / 40.9 | element 2 |
| 4 | 32.511 | 5.24 | 1.48749 / 70.2 | element 3 |
| 5 | -217.332 | d5 | air |  |
| 6 | -115.214 | 0.9 | 1.72 / 50.2 | element 4 |
| 7 | 16.623 | 2.76 | 1.84666 / 23.9 | element 5 |
| 8 | 41.956 | 2.01 | air |  |
| 9 | -36.63 | 0.9 | 1.7725 / 49.6 | element 6 |
| 10 | 270.27 | d10 | air |  |
| 11 | 21.2 | 3.7 | 1.66672 / 48.3 | element 7 |
| 12 | -138.048 | 1.23 | air |  |
| 13 | 15.576 | 4.93 | 1.497 / 81.5 | element 8 |
| 14 | -78.185 | 0.9 | 1.84666 / 23.9 | element 9 |
| 15 | 27.137 | 3.3 | air |  |
| 16 | infinity | 2.7 | air | stop |
| 17 | 98.001 | 2.2 | 1.58313 / 59.4 | element 10, asphere |
| 18 | 5000 | 3.5 | air | asphere |
| 19 | -72.058 | 1.47 | 1.8061 / 33.3 | element 11 |
| 20 | -18.816 | 0.6 | 1.6935 / 53.2 | element 12 |
| 21 | 25.574 | 3 | air |  |
| 22 | 17.937 | 2.73 | 1.48749 / 70.2 | element 13 |
| 23 | -33.932 | 2.1 | air |  |
| 24 | 205.789 | 0.6 | 1.6968 / 55.5 | element 14 |
| 25 | 11.034 | 2 | 1.54072 / 47.2 | element 15 |
| 26 | 29.745 | d26 | air |  |
| 27 | -32.721 | 3.35 | 1.762 / 40.1 | element 16 |
| 28 | -13.878 | 1 | 1.51633 / 64.1 | element 17 |
| 29 | -119.227 | d29 | air |  |
| 30 | infinity | 1.7 | 1.544 / 60 |  |
| 31 | infinity | 1.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | -7.52783E-05 | 4.89909E-07 | 7.8271E-09 | 4.08741E-11 | -1.18013E-12 |
| 18 | 0 | 4.5656E-05 | 8.72676E-07 | 1.22417E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 24.51 | mm | 0.098 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.57 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 135.79 | mm | 0.543 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 32.99 | mm | 0.132 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.74 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 40.5 | mm | 0.162 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.01 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_3` (calculated 13.9415): the printed height is that without distortion.
