# Zoom lens, 17 elements, 10.3 to 19.4 mm, f/4.12

- lens: US12411324B2/example-1
- source: US12411324B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 19.4
- f_number: 4.12
- half_field_deg: 62.03 to 48.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 17 elements and 4 aspheric surfaces. The focal length is 10.3 to 19.4 mm at f/4.12,
with a half field of 62.03 to 48.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d10 | d16 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.12 | 62.03 | 17.8 | 1.3 | 2.64 | 5.26 |
| 2 | 14.9 | 4.12 | 54.38 | 7.34 | 1.48 | 2.46 | 15.05 |
| 3 | 19.4 | 4.12 | 48.12 | 2 | 1.5 | 2.44 | 24.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.099 | 3.5 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 24.246 | 8.52 | air |  |
| 3 | 34.584 | 2.3 | 1.95375 / 32.3 | element 2 |
| 4 | 17.382 | 8.52 | air |  |
| 5 | 200.682 | 2.3 | 1.58313 / 59.4 | element 3, asphere |
| 6 | 20.705 | 10.73 | air | asphere |
| 7 | -101.447 | 1.2 | 1.497 / 81.5 | element 4 |
| 8 | 18.222 | 4.62 | 1.738 / 32.3 | element 5 |
| 9 | 478.584 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 23.744 | 1 | 1.92286 / 18.9 | element 6 |
| 12 | 10.96 | 6.27 | 1.79952 / 42.2 | element 7 |
| 13 | 673.725 | 0.84 | air |  |
| 14 | -42.651 | 1 | 1.90043 / 37.4 | element 8 |
| 15 | 13.238 | 5.04 | 1.89286 / 20.4 | element 9 |
| 16 | -61.427 | d16 | air |  |
| 17 | 25.139 | 1.2 | 2.001 / 29.1 | element 10 |
| 18 | 14.087 | 4.82 | 1.497 / 81.5 | element 11 |
| 19 | 19447.656 | 0.15 | air |  |
| 20 | 22.378 | 6.5 | 1.497 / 81.5 | element 12 |
| 21 | -22.245 | 0.2 | air |  |
| 22 | -49.519 | 1.1 | 1.90043 / 37.4 | element 13 |
| 23 | 46.1 | 0.2 | air |  |
| 24 | 21.126 | 1.5 | 2.001 / 29.1 | element 14 |
| 25 | 13.367 | 7.91 | 1.497 / 81.5 | element 15 |
| 26 | -66.503 | 1.4 | air |  |
| 27 | -27.449 | 1.5 | 1.854 / 40.4 | element 16 |
| 28 | -60.322 | d28 | air | asphere |
| 29 | -133.157 | 4.74 | 1.51633 / 64.1 | element 17 |
| 30 | -40.481 | 15.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.54297E-06 | -8.01798E-09 | 1.13131E-11 | -8.67813E-15 | 4.66323E-18 |
| 5 | 0 | 8.35841E-05 | -3.26135E-07 | 5.57011E-10 | 4.18922E-15 | 0 |
| 6 | -1.40479 | 1.30666E-04 | -2.26421E-07 | -1.41303E-09 | 7.47871E-12 | 0 |
| 28 | 0 | 3.33336E-05 | 4.06563E-08 | -2.92759E-10 | 1.68963E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.09 | mm | 0.0604 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.03 deg, position 1 | 19.4 | mm | 0.388 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.9 | mm | 0.0596 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.09 | mm | 0.0604 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 54.38 deg, position 2 | 20.8 | mm | 0.416 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.09 | mm | 0.0604 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 48.12 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 17.4379), `ih_2` (calculated 19.9539), `ih_3` (calculated
  21.2063): the printed height is that without distortion.
