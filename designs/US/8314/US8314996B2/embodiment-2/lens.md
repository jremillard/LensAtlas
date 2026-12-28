# Zoom lens, 11 elements, 5.13 to 58.49 mm, f/3.43 to 5.72

- lens: US8314996B2/embodiment-2
- source: US8314996B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 58.49
- f_number: 3.43 to 5.72
- half_field_deg: 33.64 to 3.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.13 to 58.49
mm at f/3.43 to 5.72, with a half field of 33.64 to 3.79 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.43 | 33.64 | 0.85 | 20.7 | 5.69 | 4.9 |
| 2 | 27.84 | 4.75 | 7.92 | 19.5 | 3.3 | 5.62 | 13.94 |
| 3 | 58.49 | 5.72 | 3.79 | 26.21 | 1.55 | 19.24 | 7.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.508 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 26.505 | 2.85 | 1.497 / 81.5 | element 2 |
| 3 | 117.405 | 0.2 | air |  |
| 4 | 28.036 | 2.3 | 1.6968 / 55.5 | element 3 |
| 5 | 115.344 | d5 | air |  |
| 6 | 496.06 | 0.8 | 1.83481 / 42.7 | element 4 |
| 7 | 6.978 | 3.11 | air |  |
| 8 | -19.492 | 0.65 | 1.6968 / 55.5 | element 5 |
| 9 | 27.002 | 0.95 | air |  |
| 10 | 17.132 | 1.3 | 1.94595 / 18 | element 6 |
| 11 | 86.758 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 6.129 | 2.6 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -19.64 | 1.44 | air | asphere |
| 15 | 30.262 | 0.7 | 1.8061 / 33.3 | element 8 |
| 16 | 5.458 | 0.36 | air |  |
| 17 | 7.69 | 2.2 | 1.48749 / 70.2 | element 9 |
| 18 | 43.575 | d18 | air |  |
| 19 | 16.72 | 2.5 | 1.65844 / 50.9 | element 10 |
| 20 | -30.217 | 0.8 | 1.84666 / 23.9 | element 11 |
| 21 | -745.365 | d21 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.0882654 | -3.72261E-04 | -6.26683E-06 | 7.60386E-07 | -1.17611E-08 |
| 14 | -15.4914 | 1.11231E-04 | 9.16897E-06 | 4.07239E-07 | 2.20754E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.83 | mm | 0.0233 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.64 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 27.84 | mm | 0.111 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.87 | mm | 0.0595 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.92 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 58.49 | mm | 0.234 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.72 | mm | 0.0349 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.79 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.97771): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 8.68105): paraxial focus of the printed 2-decimal spaces is
  8.68 at tele against printed BF 8.72.
