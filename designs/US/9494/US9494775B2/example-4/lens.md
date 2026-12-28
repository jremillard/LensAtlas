# Zoom lens, 13 elements, 12.89 to 62.65 mm, f/2.8 to 4.02

- lens: US9494775B2/example-4
- source: US9494775B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.89 to 62.65
- f_number: 2.8 to 4.02
- half_field_deg: 35.42 to 10.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 6 aspheric surfaces. The focal length is 12.89 to 62.65
mm at f/2.8 to 4.02, with a half field of 35.42 to 10.18 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.89 | 2.8 | 35.42 | 0.97 | 30.34 | 1.66 | 2.07 | 4.2 |
| 2 | 22.96 | 3.5 | 24.49 | 6.61 | 15.36 | 1.64 | 2.89 | 10.16 |
| 3 | 62.65 | 4.02 | 10.18 | 20.93 | 0.36 | 1.31 | 9.85 | 17.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.91 | 1.1 | 1.92286 / 18.9 | element 1 |
| 2 | 33.294 | 5.27 | 1.77886 / 45.3 | element 2 |
| 3 | 526.873 | d3 | air |  |
| 4 | -1350.514 | 0.75 | 1.91082 / 35.3 | element 3 |
| 5 | 14.73 | 7.04 | air |  |
| 6 | -31.538 | 0.62 | 1.713 / 53.9 | element 4 |
| 7 | 121.92 | 0.06 | air |  |
| 8 | 42.345 | 2.53 | 1.95906 / 17.5 | element 5 |
| 9 | -193.584 | d9 | air |  |
| 10 | infinity | -0.1 | air |  |
| 11 | 19.745 | 3.32 | 1.76802 / 49.2 | element 6, asphere |
| 12 | -314.415 | 0.1 | air | asphere |
| 13 | 11.193 | 2.69 | 1.48749 / 70.2 | element 7 |
| 14 | 25.293 | 0.55 | 2.00069 / 25.5 | element 8 |
| 15 | 13.11 | 4.96 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 21.189 | 1.61 | 1.6935 / 53.2 | element 9, asphere |
| 18 | 67.777 | 1.08 | air | asphere |
| 19 | -26.514 | 0.65 | 1.77299 / 24.8 | element 10 |
| 20 | 78.152 | 4.5 | 1.5019 / 68.5 | element 11 |
| 21 | -18.19 | d21 | air |  |
| 22 | -895.3 | 2.5 | 1.87471 / 18.9 | element 12 |
| 23 | -52.314 | 1.82 | air |  |
| 24 | -12.434 | 0.7 | 1.85135 / 40.1 | element 13, asphere |
| 25 | -20.046 | d25 | air | asphere |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 6.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0.645059 | -1.56968E-05 | 2.42033E-08 | 0 |
| 12 | 0 | 3.71787E-06 | 7.01201E-08 | 0 |
| 17 | 0 | -1.11386E-05 | 3.79824E-07 | 2.41366E-09 |
| 18 | 0 | 5.86535E-05 | 7.68295E-07 | 1.04881E-08 |
| 24 | 0 | -1.22163E-05 | 3.9574E-06 | -2.73442E-08 |
| 25 | 0 | -3.2389E-05 | 2.96566E-06 | -2.20507E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.89 | mm | 0.0516 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.68 | mm | 0.0467 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.42 deg, position 1 | 9.17 | mm | 0.183 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 22.96 | mm | 0.0918 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.64 | mm | 0.0706 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.49 deg, position 2 | 10.46 | mm | 0.209 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 62.65 | mm | 0.251 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 24.63 | mm | 0.0985 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.18 deg, position 3 | 11.25 | mm | 0.225 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 7.87135), `ih_2` (calculated 10.0571): the printed height
  is that without distortion.
