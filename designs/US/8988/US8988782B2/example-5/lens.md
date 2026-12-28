# Zoom lens, 8 elements, 3.69 to 22.6 mm, f/2.88 to 6.08

- lens: US8988782B2/example-5
- source: US8988782B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 22.6
- f_number: 2.88 to 6.08
- half_field_deg: 41.8 to 9.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.69 to 22.6 mm
at f/2.88 to 6.08, with a half field of 41.8 to 9.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.69 | 2.88 | 41.8 | 16.49 | 0.85 | 1.81 | 4.31 |
| 2 | 12.68 | 4.48 | 16.99 | 2.3 | 9.43 | 3.42 | 4.5 |
| 3 | 22.6 | 6.08 | 9.73 | 0.54 | 11.78 | 12.87 | 3.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1009.011 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.613 | 2.28 | air | asphere |
| 3 | 10.086 | 1.4 | 2.14352 / 17.8 | element 2 |
| 4 | 18.318 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 6.727 | 1.82 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -598.304 | 0.2 | air | asphere |
| 8 | 7.165 | 0.89 | 1.497 / 81.5 | element 4 |
| 9 | 24.074 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 4.957 | 1.13 | air |  |
| 11 | -26.844 | 0.96 | 1.55332 / 71.7 | element 6 |
| 12 | -5.99 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 33.937 | 0.7 | 1.48749 / 70.2 | element 7 |
| 15 | 11.087 | d15 | air |  |
| 16 | 19.516 | 1.58 | 1.58313 / 59.4 | element 8 |
| 17 | -28.181 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 20849.6 | -1.48263E-04 | 3.38776E-06 | -5.78204E-08 | 3.03175E-10 |
| 2 | -1.72158 | 9.21392E-04 | -1.50267E-05 | 3.16069E-07 | -7.24765E-09 |
| 6 | -0.26333 | -2.3139E-04 | -1.43472E-05 | 1.90977E-06 | -2.43012E-07 |
| 7 | 26221.5 | 4.46263E-04 | -6.27347E-06 | 1.1837E-06 | -2.6506E-07 |
| 12 | 0.10366 | -1.00949E-04 | -2.14546E-05 | 4.67602E-07 | -1.22743E-07 |
| 17 | 12.8187 | 3.17859E-04 | -1.23295E-05 | 6.23264E-07 | -1.10328E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.98 | mm | 0.0199 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.8 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.68 | mm | 0.0507 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.18 | mm | 0.0207 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.99 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 22.6 | mm | 0.0904 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.76 | mm | 0.015 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.73 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.86686), `ih_3` (calculated 3.99475): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 3.71502): printed BF is the tabulated spacing to the image;
  the paraxial focus of the printed data (group focal lengths agree) lies 0.04 mm short of it.
