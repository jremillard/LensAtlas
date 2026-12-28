# Zoom lens, 12 elements, 4.4 to 76 mm, f/2.87 to 5.16

- lens: US8169711B2/embodiment-1
- source: US8169711B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 4.4 to 76
- f_number: 2.87 to 5.16
- half_field_deg: 38.4 to 2.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.4 to 76 mm at f/2.87 to
5.16, with a half field of 38.4 to 2.92 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d22 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.87 | 38.4 | 0.7 | 33.95 | 8.09 | 1.49 | 6.62 | 6.32 | 1.005131 |
| 2 | 12.24 | 4.11 | 17.57 | 17.48 | 15.34 | 1.5 | 8.33 | 6.38 | 6.95 | 1.012077 |
| 3 | 126 | 5.79 | 1.76 | 70.12 | 1.5 | 1.5 | 7.24 | 20.6 | 8.81 | 0.992567 |
| 4 | 5.68 | 3.18 | 34.31 | 3.76 | 28.34 | 5.44 | 3.07 | 7.4 | 5.56 | 1.000973 |
| 5 | 26.26 | 4.6 | 8.39 | 37.03 | 6.23 | 2.32 | 11.2 | 3.66 | 13.36 | 0.989843 |
| 6 | 76 | 5.16 | 2.92 | 62.97 | 1.78 | 2.24 | 8.59 | 9.86 | 16.57 | 1.015978 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.057 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 56.611 | 4.8 | 1.497 / 81.5 | element 2 |
| 3 | -371.639 | 0.2 | air |  |
| 4 | 57.012 | 3.6 | 1.63854 / 55.4 | element 3 |
| 5 | 362.533 | d5 | air |  |
| 6 | 84.809 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 9.4 | 2.2 | air |  |
| 8 | 19.326 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 11.638 | 3.1 | air |  |
| 10 | -29.711 | 0.7 | 1.883 / 40.8 | element 6 |
| 11 | 209.523 | 0.2 | air |  |
| 12 | 19.736 | 2.2 | 1.94595 / 18 | element 7 |
| 13 | 171.363 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | infinity | d15 | air |  |
| 16 | 10.92 | 3 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -68.199 | 2.9 | air | asphere |
| 18 | 31.202 | 0.7 | 1.84666 / 23.9 | element 9 |
| 19 | 10.431 | 0.5 | air |  |
| 20 | 18.136 | 2 | 1.48749 / 70.2 | element 10 |
| 21 | -16.995 | 0.3 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 50.866 | 1 | 1.48749 / 70.2 | element 11 |
| 24 | 16.232 | d24 | air |  |
| 25 | 16.609 | 2 | 1.48749 / 70.2 | element 12 |
| 26 | 84.51 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -1.61056 | 5.88474E-05 | -2.17606E-08 | -1.41631E-08 |
| 17 | 106.337 | 8.76505E-05 | 1.48376E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.98 | mm | 0.0319 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.4 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.24 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.61 | mm | 0.0344 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.57 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 126 | mm | 0.504 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.47 | mm | 0.063 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.76 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 5.68 | mm | 0.0227 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 7.22 | mm | 0.0289 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 34.31 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 26.26 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 15.02 | mm | 0.0601 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 8.39 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_6 | focal length | position 6 | 76 | mm | 0.304 | printed | TABLE-US-00001 or the text next to it |
| bf_6 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 6 | 18.23 | mm | 0.0729 | printed | TABLE-US-00001 or the text next to it |
| ih_6 | image height of the chief ray, magnitude | 2.92 deg, position 6 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.04549), `ih_4` (calculated 3.57874): the printed height
  is that without distortion.
