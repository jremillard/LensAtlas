# Zoom lens, 11 elements, 4.4 to 30.51 mm, f/2.87 to 4.43

- lens: US7982967B2/example-6
- source: US7982967B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.4 to 30.51
- f_number: 2.87 to 4.43
- half_field_deg: 38.4 to 7.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.4 to 30.51 mm
at f/2.87 to 4.43, with a half field of 38.4 to 7.24 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.87 | 38.4 | 0.7 | 37.5 | 4.67 | 4.39 | 8.43 | 0.997482 |
| 2 | 12.45 | 3.72 | 17.29 | 15.9 | 14.14 | 2.03 | 5.08 | 15.12 | 0.997296 |
| 3 | 125.8 | 5.29 | 1.76 | 57.4 | 1.77 | 1.49 | 26.19 | 8.44 | 1.006291 |
| 4 | 5.6 | 3.08 | 34.67 | 2.65 | 29.97 | 3.26 | 4.71 | 9.67 | 1.001933 |
| 5 | 30.51 | 4.43 | 7.24 | 36.95 | 4.26 | 4.42 | 7.38 | 19.46 | 1.007031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.13 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 49.168 | 5.3 | 1.497 / 81.5 | element 2 |
| 3 | -306.751 | 0.2 | air |  |
| 4 | 47.423 | 4 | 1.60311 / 60.6 | element 3 |
| 5 | 244.092 | d5 | air |  |
| 6 | 125.918 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 9.205 | 2.9 | air |  |
| 8 | 28.888 | 0.8 | 1.7495 / 35.3 | element 5 |
| 9 | 15.498 | 2.5 | air |  |
| 10 | -45.767 | 0.7 | 1.883 / 40.8 | element 6 |
| 11 | 60.35 | 0.2 | air |  |
| 12 | 18.906 | 2 | 1.94595 / 18 | element 7 |
| 13 | 150.721 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.059 | 3 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -36.715 | 2.71 | air | asphere |
| 17 | 27.438 | 0.7 | 1.84666 / 23.9 | element 9 |
| 18 | 8.346 | 0.7 | air |  |
| 19 | 50.721 | 2 | 1.48749 / 70.2 | element 10 |
| 20 | -30.612 | 0.3 | air |  |
| 21 | infinity | d21 | air |  |
| 22 | 17.152 | 2 | 1.48749 / 70.2 | element 11 |
| 23 | -3143.213 | d23 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.767825 | -4.72209E-05 | -1.75704E-07 | -2.90762E-09 |
| 16 | 10.7345 | 4.03793E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.09 | mm | 0.0404 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.4 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 12.45 | mm | 0.0498 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.78 | mm | 0.0671 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.29 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 125.8 | mm | 0.503 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.1 | mm | 0.0629 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.76 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 5.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 11.33 | mm | 0.0453 | printed | TABLE-US-00006 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 34.67 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_5 | focal length | position 5 | 30.51 | mm | 0.122 | printed | TABLE-US-00006 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 21.12 | mm | 0.0845 | printed | TABLE-US-00006 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 7.24 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.07409), `ih_4` (calculated 3.57456): the printed height
  is that without distortion.
