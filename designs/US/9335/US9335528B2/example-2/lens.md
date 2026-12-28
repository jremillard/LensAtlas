# Zoom lens, 13 elements, 4.36 to 131.64 mm, f/3.22 to 7.1

- lens: US9335528B2/example-2
- source: US9335528B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.36 to 131.64
- f_number: 3.22 to 7.1
- half_field_deg: 37.41 to 1.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 4.36 to 131.64
mm at f/3.22 to 7.1, with a half field of 37.41 to 1.69 degrees. The table gives 5 positions.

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
| 1 | 4.36 | 3.22 | 37.41 | 0.38 | 25.11 | 1.75 | 2.33 | 6.18 |
| 2 | 6.97 | 3.67 | 28.1 | 4.02 | 16.95 | 1.7 | 2.61 | 9.11 |
| 3 | 15.56 | 4.61 | 13.99 | 12.04 | 8.99 | 2.06 | 2.85 | 14.86 |
| 4 | 69.89 | 5.74 | 3.17 | 26.84 | 1.9 | 6.96 | 9.19 | 13.07 |
| 5 | 131.64 | 7.1 | 1.69 | 29.52 | 0.9 | 6.29 | 19.03 | 3.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.868 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 26.679 | 3.6 | 1.497 / 81.5 | element 2 |
| 3 | -2720.515 | 0.05 | air |  |
| 4 | 28.174 | 2.2 | 1.60311 / 60.6 | element 3 |
| 5 | 83.192 | d5 | air |  |
| 6 | 82.613 | 0.45 | 1.83481 / 42.7 | element 4 |
| 7 | 5.873 | 3.8 | air |  |
| 8 | -20.425 | 0.35 | 1.83481 / 42.7 | element 5 |
| 9 | 20.425 | 0.05 | air |  |
| 10 | 12.635 | 1.7 | 1.95906 / 17.5 | element 6 |
| 11 | 101.842 | d11 | air |  |
| 12 | infinity | -0.5 | air |  |
| 13 | 7.002 | 2.1 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -59.115 | 1.34 | air | asphere |
| 15 | infinity | 0.76 | air | stop |
| 16 | 8.034 | 0.4 | 1.84666 / 23.9 | element 8 |
| 17 | 5.135 | 0.42 | air |  |
| 18 | 8.027 | 2.2 | 1.4971 / 81.6 | element 9, asphere |
| 19 | -59.754 | 0 | air | asphere |
| 20 | infinity | d20 | air |  |
| 21 | -23.576 | 0.4 | 1.7725 / 49.6 | element 10 |
| 22 | 6.762 | 1.35 | 1.69895 / 30.1 | element 11 |
| 23 | 37.986 | d23 | air |  |
| 24 | 19.904 | 2.9 | 1.83481 / 42.7 | element 12 |
| 25 | -13.939 | 0.4 | 1.92286 / 18.9 | element 13 |
| 26 | -41.146 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.403252 | 1.24062E-04 | -7.75484E-06 | -5.6811E-07 |
| 14 | -441.432 | 3.35069E-04 | -2.8763E-05 | 0 |
| 18 | -0.519192 | 1.21163E-03 | -7.90248E-05 | 7.55341E-07 |
| 19 | 0 | 7.00885E-04 | -6.25617E-05 | -1.54134E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.36 | mm | 0.0174 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.84 | mm | 0.0314 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.41 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 6.97 | mm | 0.0279 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.77 | mm | 0.0431 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.1 deg, position 2 | 3.72 | mm | 0.0744 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 15.56 | mm | 0.0622 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.52 | mm | 0.0661 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.99 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 69.89 | mm | 0.28 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 14.73 | mm | 0.0589 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 3.17 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 131.64 | mm | 0.527 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 5.3 | mm | 0.0658 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 1.69 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.92513), `ih_2` (calculated 3.56644), `ih_4` (calculated
  3.80118): the printed height is that without distortion.
