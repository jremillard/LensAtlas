# Zoom lens, 11 elements, 4.4 to 68.24 mm, f/2.87 to 5.16

- lens: US8169711B2/embodiment-2
- source: US8169711B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 4.4 to 68.24
- f_number: 2.87 to 5.16
- half_field_deg: 38.4 to 3.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.4 to 68.24 mm at f/2.87
to 5.16, with a half field of 38.4 to 3.25 degrees. The table gives 6 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.87 | 38.4 | 0.7 | 28.62 | 13.4 | 4.5 | 9.8 | 0.991595 |
| 2 | 13.75 | 4.03 | 15.73 | 23.54 | 13.8 | 1.79 | 5.33 | 17.35 | 0.993966 |
| 3 | 126 | 6 | 1.76 | 70.65 | 1.5 | 1.5 | 30.67 | 10.79 | 0.996687 |
| 4 | 5.83 | 3.09 | 33.62 | 5.18 | 24.18 | 8.97 | 5.85 | 10.5 | 0.998077 |
| 5 | 33 | 4.78 | 6.7 | 46.11 | 6.14 | 1.64 | 6.09 | 23.84 | 1.001715 |
| 6 | 68.24 | 5.16 | 3.25 | 62.26 | 2.54 | 2.22 | 14.53 | 22.28 | 0.995775 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.339 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 55.193 | 4.8 | 1.497 / 81.5 | element 2 |
| 3 | -405.444 | 0.2 | air |  |
| 4 | 57.441 | 3.6 | 1.7725 / 49.6 | element 3 |
| 5 | 290.583 | d5 | air |  |
| 6 | 45.04 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.549 | 3 | air |  |
| 8 | 46.494 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 15.757 | 2.4 | air |  |
| 10 | -32.583 | 0.7 | 1.883 / 40.8 | element 6 |
| 11 | -203.364 | 0.2 | air |  |
| 12 | 20.052 | 2.2 | 1.94595 / 18 | element 7 |
| 13 | 139.009 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | infinity | d15 | air |  |
| 16 | 10.224 | 3 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -110.324 | 3.13 | air | asphere |
| 18 | 33.261 | 0.7 | 1.84666 / 23.9 | element 9 |
| 19 | 10.27 | 0.5 | air |  |
| 20 | 29.207 | 2 | 1.48749 / 70.2 | element 10 |
| 21 | -19.306 | 0.3 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 21.83 | 2 | 1.48749 / 70.2 | element 11 |
| 24 | 87.057 | d24 | air |  |
| 25 | infinity | 1 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -1.98557 | 1.18348E-04 | -4.37232E-07 | -2.02908E-09 |
| 17 | 166.321 | 2.36275E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.46 | mm | 0.0458 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.4 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.75 | mm | 0.055 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.01 | mm | 0.076 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.73 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 126 | mm | 0.504 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.45 | mm | 0.063 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.76 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 5.83 | mm | 0.0233 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 12.16 | mm | 0.0486 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 33.62 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 33 | mm | 0.132 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 25.5 | mm | 0.102 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 6.7 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_6 | focal length | position 6 | 68.24 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| bf_6 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 6 | 23.94 | mm | 0.0958 | printed | TABLE-US-00002 or the text next to it |
| ih_6 | image height of the chief ray, magnitude | 3.25 deg, position 6 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.10851), `ih_4` (calculated 3.6804): the printed height is
  that without distortion.
