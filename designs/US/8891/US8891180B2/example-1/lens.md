# Zoom lens, 11 elements, 5.14 to 51.92 mm, f/3.62 to 5.34

- lens: US8891180B2/example-1
- source: US8891180B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.14 to 51.92
- f_number: 3.62 to 5.34
- half_field_deg: 33.57 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system, and image pickup apparatus
having the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.14 to 51.92 mm
at f/3.62 to 5.34, with a half field of 33.57 to 4.27 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 3.62 | 33.57 | 0.7 | 22.85 | 5.55 | 5.83 |
| 2 | 26.87 | 5.15 | 8.21 | 18.67 | 4.65 | 3.76 | 16.17 |
| 3 | 91.96 | 6.45 | 2.41 | 30.05 | 0.1 | 23.13 | 6.34 |
| 4 | 10.57 | 4.33 | 20.14 | 6.87 | 11.51 | 5.33 | 10.39 |
| 5 | 51.92 | 5.34 | 4.27 | 26.95 | 2.47 | 11.02 | 12.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.355 | 0.7 | 1.85478 / 24.8 | element 1 |
| 2 | 27.876 | 2.8 | 1.497 / 81.5 | element 2 |
| 3 | 186.575 | 0.2 | air |  |
| 4 | 30.333 | 2.2 | 1.6968 / 55.5 | element 3 |
| 5 | 124.611 | d5 | air |  |
| 6 | 131.6 | 0.65 | 1.804 / 46.6 | element 4 |
| 7 | 6.543 | 3.75 | air |  |
| 8 | -17.777 | 0.5 | 1.6968 / 55.5 | element 5 |
| 9 | 55.432 | 0.2 | air |  |
| 10 | 15.111 | 1.25 | 1.95906 / 17.5 | element 6 |
| 11 | 45.565 | d11 | air |  |
| 12 | 20 | 0.1 | air | stop |
| 13 | 5.625 | 2.2 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -25.277 | 0.62 | air | asphere |
| 15 | 14.271 | 0.7 | 1.8061 / 33.3 | element 8 |
| 16 | 4.838 | 0.38 | air |  |
| 17 | 7.477 | 1.4 | 1.48749 / 70.2 | element 9 |
| 18 | 17.169 | 0.9 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 18.33 | 1.85 | 1.7725 / 49.6 | element 10 |
| 21 | -38.5 | 0.5 | 1.80518 / 25.4 | element 11 |
| 22 | 107.333 | d22 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.00573745 | -4.78728E-04 | -1.47023E-05 | 2.45877E-07 | -3.61188E-08 |
| 14 | -9.934 | 1.11861E-04 | -5.24268E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.49 | mm | 0.03 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.57 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 26.87 | mm | 0.107 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.83 | mm | 0.0713 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.21 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 91.96 | mm | 0.368 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.41 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 10.57 | mm | 0.0423 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 12.05 | mm | 0.0482 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 20.14 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 51.92 | mm | 0.208 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 14.64 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.27 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.00567), `ih_4` (calculated 3.77427): the printed height
  is that without distortion.
