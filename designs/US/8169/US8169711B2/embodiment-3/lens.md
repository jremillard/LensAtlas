# Zoom lens, 12 elements, 4.39 to 68.05 mm, f/2.87 to 5.21

- lens: US8169711B2/embodiment-3
- source: US8169711B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 4.39 to 68.05
- f_number: 2.87 to 5.21
- half_field_deg: 38.47 to 3.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.39 to 68.05 mm at
f/2.87 to 5.21, with a half field of 38.47 to 3.26 degrees. The table gives 6 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d22 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.39 | 2.87 | 38.47 | 0.7 | 28.06 | 14.55 | 5.61 | 3 | 0.994072 |
| 2 | 13.56 | 3.97 | 15.95 | 23.36 | 14.45 | 1.81 | 4.75 | 12.14 | 1.000928 |
| 3 | 126 | 6 | 1.76 | 70.5 | 1.54 | 1.76 | 34.5 | 1.45 | 0.98369 |
| 4 | 5.78 | 3.09 | 33.82 | 5.12 | 24.04 | 9.74 | 6.8 | 3.82 | 0.994175 |
| 5 | 32.76 | 4.79 | 6.75 | 45.9 | 6.85 | 1.5 | 4.39 | 19.82 | 0.992739 |
| 6 | 68.05 | 5.21 | 3.26 | 62.08 | 2.88 | 2.29 | 13.57 | 17.63 | 0.990983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.982 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 55.176 | 4.8 | 1.497 / 81.5 | element 2 |
| 3 | -400.383 | 0.2 | air |  |
| 4 | 57.434 | 3.6 | 1.7725 / 49.6 | element 3 |
| 5 | 289.31 | d5 | air |  |
| 6 | 45.476 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.621 | 3 | air |  |
| 8 | 45.507 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 15.484 | 2.4 | air |  |
| 10 | -31.976 | 0.7 | 1.883 / 40.8 | element 6 |
| 11 | -209.188 | 0.2 | air |  |
| 12 | 20.238 | 2.2 | 1.94595 / 18 | element 7 |
| 13 | 165.651 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | infinity | d15 | air |  |
| 16 | 10.476 | 3 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -109.714 | 3.19 | air | asphere |
| 18 | 33.725 | 0.7 | 1.84666 / 23.9 | element 9 |
| 19 | 10.497 | 0.5 | air |  |
| 20 | 27.571 | 2 | 1.48749 / 70.2 | element 10 |
| 21 | -19.367 | 0.3 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 22.82 | 2 | 1.48749 / 70.2 | element 11 |
| 24 | 52.535 | d24 | air |  |
| 25 | 61.754 | 1.5 | 1.48749 / 70.2 | element 12 |
| 26 | 234.087 | 5.15 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -2.02238 | 1.16754E-04 | -3.86292E-07 | -2.33352E-09 |
| 17 | 153.505 | 2.84066E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.0176 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.81 | mm | 0.0272 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.47 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 13.56 | mm | 0.0542 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.81 | mm | 0.0272 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.95 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 126 | mm | 0.504 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.81 | mm | 0.063 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.76 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 5.78 | mm | 0.0231 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.81 | mm | 0.0272 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 33.82 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 32.76 | mm | 0.131 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 6.81 | mm | 0.0272 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 6.75 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_6 | focal length | position 6 | 68.05 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| bf_6 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 6 | 6.81 | mm | 0.034 | printed | TABLE-US-00003 or the text next to it |
| ih_6 | image height of the chief ray, magnitude | 3.26 deg, position 6 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.11079), `ih_4` (calculated 3.68102): the printed height
  is that without distortion.
