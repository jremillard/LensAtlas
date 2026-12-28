# Zoom lens, 13 elements, 4.71 to 131.62 mm, f/3.38 to 7.1

- lens: US9335528B2/example-4
- source: US9335528B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.71 to 131.62
- f_number: 3.38 to 7.1
- half_field_deg: 35.27 to 1.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 4.71 to 131.62
mm at f/3.38 to 7.1, with a half field of 35.27 to 1.69 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.71 | 3.38 | 35.27 | 0.52 | 27.41 | 1.7 | 4.36 | 7.71 |
| 2 | 7.28 | 3.7 | 27.06 | 4.12 | 18.97 | 2.11 | 4.98 | 10.14 |
| 3 | 15.24 | 4.32 | 14.27 | 12.04 | 10.49 | 3.33 | 5.88 | 14.9 |
| 4 | 71.19 | 5.67 | 3.12 | 26.45 | 2.07 | 10.67 | 9.13 | 15.18 |
| 5 | 131.62 | 7.1 | 1.69 | 29.06 | 0.9 | 10.32 | 18.79 | 5.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.003 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 26.853 | 3.8 | 1.497 / 81.5 | element 2 |
| 3 | -1393.836 | 0.05 | air |  |
| 4 | 27.837 | 2.2 | 1.60311 / 60.6 | element 3 |
| 5 | 76.987 | d5 | air |  |
| 6 | 105.756 | 0.45 | 1.83481 / 42.7 | element 4 |
| 7 | 6.113 | 3.8 | air |  |
| 8 | -21.15 | 0.35 | 1.83481 / 42.7 | element 5 |
| 9 | 21.15 | 0.05 | air |  |
| 10 | 12.889 | 1.7 | 1.95906 / 17.5 | element 6 |
| 11 | 134.196 | d11 | air |  |
| 12 | infinity | -0.5 | air |  |
| 13 | 7.316 | 2.1 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -84.419 | 1.34 | air | asphere |
| 15 | infinity | 0.76 | air | stop |
| 16 | 8.199 | 0.4 | 1.84666 / 23.9 | element 8 |
| 17 | 5.087 | 0.42 | air |  |
| 18 | 8.531 | 2.2 | 1.4971 / 81.6 | element 9, asphere |
| 19 | -109.04 | 0 | air | asphere |
| 20 | infinity | d20 | air |  |
| 21 | -22.631 | 0.4 | 1.7725 / 49.6 | element 10 |
| 22 | 7.467 | 1.35 | 1.69895 / 30.1 | element 11 |
| 23 | 756.603 | d23 | air |  |
| 24 | 24.27 | 2.9 | 1.83481 / 42.7 | element 12 |
| 25 | -12.844 | 0.4 | 1.92286 / 18.9 | element 13 |
| 26 | -33.181 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.222323 | 2.15637E-04 | -1.68855E-06 | -1.73831E-07 |
| 14 | -520.277 | 6.42911E-04 | -2.18219E-05 | 0 |
| 18 | -0.92519 | 1.11005E-03 | -4.5265E-05 | -4.69699E-06 |
| 19 | 0 | 2.96495E-04 | -5.37697E-05 | -3.43529E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.71 | mm | 0.0188 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.37 | mm | 0.0375 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.27 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 7.28 | mm | 0.0291 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.06 deg, position 2 | 3.72 | mm | 0.0744 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 15.24 | mm | 0.061 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.56 | mm | 0.0662 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.27 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 71.19 | mm | 0.285 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 16.84 | mm | 0.0674 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 3.12 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 131.62 | mm | 0.526 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 7.43 | mm | 0.0658 | printed | TABLE-US-00004 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 1.69 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.95086), `ih_2` (calculated 3.55004): the printed height
  is that without distortion.
