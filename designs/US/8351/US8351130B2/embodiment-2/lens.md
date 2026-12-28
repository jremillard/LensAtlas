# Zoom lens, 10 elements, 5.15 to 25.4 mm, f/2.77 to 3.94

- lens: US8351130B2/embodiment-2
- source: US8351130B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.15 to 25.4
- f_number: 2.77 to 3.94
- half_field_deg: 34.1 to 8.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 10 elements and 4 aspheric surfaces. The focal length is 5.15 to 25.4 mm at
f/2.77 to 3.94, with a half field of 34.1 to 8.67 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.77 | 34.1 | 0.7 | 28.44 | 10.47 | 3.94 | 2.81 | 7.56 |
| 2 | 12.83 | 4.02 | 16.81 | 10.8 | 15.02 | 2.86 | 3.29 | 5.45 | 14.66 |
| 3 | 99.99 | 6 | 2.22 | 44.79 | 2.06 | 1.74 | 9.9 | 17.09 | 10.05 |
| 4 | 6.63 | 3.19 | 30.31 | 2.1 | 24.63 | 6.53 | 4.2 | 3.99 | 8.39 |
| 5 | 25.4 | 3.94 | 8.67 | 25.99 | 5.67 | 6.21 | 2.21 | 8.03 | 19.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.679 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 40.231 | 0.2 | air |  |
| 3 | 28.101 | 5 | 1.497 / 81.5 | element 2, asphere |
| 4 | -86.856 | d4 | air | asphere |
| 5 | 189.77 | 1 | 1.883 / 40.8 | element 3 |
| 6 | 8.053 | 3.6 | air |  |
| 7 | -27.748 | 0.7 | 1.83481 / 42.7 | element 4 |
| 8 | 55.972 | 0.2 | air |  |
| 9 | 17.318 | 2 | 1.94595 / 18 | element 5 |
| 10 | 111.345 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 9.189 | 3 | 1.58313 / 59.4 | element 6, asphere |
| 13 | -194.351 | 1.93 | air | asphere |
| 14 | 21.684 | 0.7 | 1.84666 / 23.9 | element 7 |
| 15 | 9.089 | 0.8 | air |  |
| 16 | 25.828 | 2 | 1.48749 / 70.2 | element 8 |
| 17 | -15.243 | 0.3 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | -47.772 | 1 | 1.48749 / 70.2 | element 9 |
| 20 | 24.121 | d20 | air |  |
| 21 | 18.098 | 2 | 1.48749 / 70.2 | element 10 |
| 22 | -132.406 | d22 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.266095 | -9.22048E-07 | -1.26585E-09 | 2.1217E-12 |
| 4 | -1.52648 | 2.13694E-06 | -9.50786E-10 | 2.70734E-12 |
| 12 | -1.65289 | 1.6798E-04 | -7.48837E-08 | 1.02683E-08 |
| 13 | -121.619 | 9.5163E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.22 | mm | 0.0369 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.1 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.83 | mm | 0.0513 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.32 | mm | 0.0653 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.81 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 99.99 | mm | 0.4 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.71 | mm | 0.05 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.22 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 6.63 | mm | 0.0265 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.05 | mm | 0.0402 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 30.31 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 25.4 | mm | 0.102 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 21.63 | mm | 0.0865 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 8.67 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.06639), `ih_4` (calculated 3.5443): the printed height is
  that without distortion.
