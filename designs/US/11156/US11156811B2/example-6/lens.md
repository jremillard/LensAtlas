# Zoom lens, 21 elements, 29.24 to 180 mm, f/4 to 7.1

- lens: US11156811B2/example-6
- source: US11156811B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.24 to 180
- f_number: 4 to 7.1
- half_field_deg: 33.02 to 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
21 elements and 2 aspheric surfaces. The focal length is 29.24 to 180 mm at f/4 to 7.1, with a half
field of 33.02 to 6.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d29 | d32 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.24 | 4 | 33.02 | 0.75 | 45.62 | 1.58 | 17.2 | 24.16 |
| 2 | 75.66 | 5.6 | 15.96 | 23.41 | 16.35 | 4.94 | 7.3 | 64.25 |
| 3 | 180 | 7.1 | 6.85 | 58.25 | 2.35 | 6.38 | 10.64 | 67.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.867 | 2 | 1.71736 / 29.5 | element 1 |
| 2 | 62.763 | 8.37 | 1.497 / 81.5 | element 2 |
| 3 | 467.133 | 0.15 | air |  |
| 4 | 86.446 | 5.63 | 1.497 / 81.5 | element 3 |
| 5 | 424.221 | d5 | air |  |
| 6 | 144.563 | 1.5 | 2.001 / 29.1 | element 4 |
| 7 | 24.7 | 9.62 | air |  |
| 8 | -65.187 | 1.4 | 1.53775 / 74.7 | element 5 |
| 9 | 30.87 | 6.2 | 1.89286 / 20.4 | element 6 |
| 10 | 1140.221 | 5.68 | air |  |
| 11 | -30.415 | 1.41 | 1.834 / 37.2 | element 7 |
| 12 | -45.389 | d12 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 34.405 | 3.42 | 1.65412 / 39.7 | element 8 |
| 15 | -520.001 | 2.7 | air |  |
| 16 | 25.984 | 5.01 | 1.64769 / 33.8 | element 9 |
| 17 | -224.877 | 1 | 1.95375 / 32.3 | element 10 |
| 18 | 24.176 | 1.7 | air |  |
| 19 | 36.975 | 1.35 | 1.95375 / 32.3 | element 11 |
| 20 | 20.024 | 3.98 | 1.6935 / 50.8 | element 12 |
| 21 | -191.7 | 1.8 | air |  |
| 22 | -41.708 | 2.65 | 1.834 / 37.2 | element 13 |
| 23 | -20.186 | 1 | 1.74951 / 35.3 | element 14 |
| 24 | 74.292 | 5.84 | air |  |
| 25 | 74.841 | 4 | 1.58313 / 59.4 | element 15, asphere |
| 26 | -48.467 | 5.06 | air | asphere |
| 27 | 47.804 | 1.5 | 1.90366 / 31.3 | element 16 |
| 28 | 32.62 | 8.25 | 1.497 / 81.5 | element 17 |
| 29 | -29.76 | d29 | air |  |
| 30 | 1233.213 | 1.35 | 1.91082 / 35.3 | element 18 |
| 31 | 21.631 | 3.44 | 1.85478 / 24.8 | element 19 |
| 32 | 49.918 | d32 | air |  |
| 33 | -45.11 | 1.5 | 1.7859 / 44.2 | element 20 |
| 34 | 39.91 | 7.77 | 1.91082 / 35.3 | element 21 |
| 35 | -105.846 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 25 | 0 | -3.59578E-06 | 1.91992E-08 | -1.52359E-10 | 1.52529E-12 | -3.30375E-15 |
| 26 | 0 | 9.68797E-06 | 2.15863E-08 | 3.33224E-12 | 3.37236E-14 | 2.13975E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.24 | mm | 0.117 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 24.16 | mm | 0.0966 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.02 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 75.66 | mm | 0.303 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.25 | mm | 0.257 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.96 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 180 | mm | 0.72 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.25 | mm | 0.269 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.85 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 16.949): the printed height is that without distortion.
