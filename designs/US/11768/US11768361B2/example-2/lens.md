# Zoom lens, 20 elements, 24.72 to 280 mm, f/4.12 to 6.49

- lens: US11768361B2/example-2
- source: US11768361B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 280
- f_number: 4.12 to 6.49
- half_field_deg: 37.55 to 4.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 20 elements and 2 aspheric surfaces. The focal length is 24.72 to 280 mm at f/4.12 to 6.49, with
a half field of 37.55 to 4.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d28 | d31 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4.12 | 37.55 | 1.38 | 28.33 | 16.88 | 11.01 | 5.06 | 14.32 |
| 2 | 87.89 | 5.4 | 13.83 | 37.17 | 12.7 | 6.13 | 7.37 | 16.15 | 43.02 |
| 3 | 280 | 6.49 | 4.42 | 73.03 | 1.5 | 1.86 | 6.8 | 27.63 | 51.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.617 | 2.4 | 1.90366 / 31.3 | element 1 |
| 2 | 83.786 | 8.23 | 1.497 / 81.5 | element 2 |
| 3 | -602.682 | 0.15 | air |  |
| 4 | 80.922 | 6.25 | 1.497 / 81.5 | element 3 |
| 5 | 786.036 | d5 | air |  |
| 6 | -2448.226 | 1.75 | 1.76385 / 48.5 | element 4 |
| 7 | 26.241 | 5.61 | air |  |
| 8 | -76.263 | 1.44 | 1.62299 / 58.2 | element 5 |
| 9 | 29.07 | 4.3 | 1.89286 / 20.4 | element 6 |
| 10 | 599.552 | 2.04 | air |  |
| 11 | -45.493 | 1.2 | 1.8515 / 40.8 | element 7 |
| 12 | -249.022 | d12 | air |  |
| 13 | 36.811 | 2.94 | 1.91082 / 35.3 | element 8 |
| 14 | -198.958 | 1.5 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 34.864 | 3.31 | 1.6398 / 34.5 | element 9 |
| 17 | -83.784 | 1 | 2.001 / 29.1 | element 10 |
| 18 | 34.81 | 1 | air |  |
| 19 | 33.613 | 1 | 2.00069 / 25.5 | element 11 |
| 20 | 21.338 | 3.89 | 1.56732 / 42.8 | element 12 |
| 21 | -70.458 | 1.69 | air |  |
| 22 | -31.23 | 1 | 2.00069 / 25.5 | element 13 |
| 23 | -105.706 | d23 | air |  |
| 24 | -51.413 | 2.53 | 1.58313 / 59.4 | element 14, asphere |
| 25 | -34.214 | 0.28 | air | asphere |
| 26 | 40.125 | 1.3 | 1.85478 / 24.8 | element 15 |
| 27 | 32.879 | 8.78 | 1.497 / 81.5 | element 16 |
| 28 | -28.072 | d28 | air |  |
| 29 | 220.444 | 4.74 | 1.92286 / 18.9 | element 17 |
| 30 | -48.49 | 1.43 | 1.90366 / 31.3 | element 18 |
| 31 | 33.02 | d31 | air |  |
| 32 | 242.194 | 1.82 | 1.53775 / 74.7 | element 19 |
| 33 | 60 | 4.14 | 1.84666 / 23.8 | element 20 |
| 34 | 130.522 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 24 | 0 | -4.79661E-07 | 1.44401E-07 | 5.68696E-10 | -2.79803E-13 | -1.23021E-14 |
| 25 | 0 | 1.72868E-05 | 1.42782E-07 | 3.68424E-10 | 2.17951E-12 | -1.70751E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.32 | mm | 0.0573 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.55 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 87.89 | mm | 0.352 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.02 | mm | 0.172 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.83 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 280 | mm | 1.12 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.45 | mm | 0.206 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.42 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 16.7737), `ih_2` (calculated 22.8008), `ih_3` (calculated
  22.6526): the printed height is that without distortion.
