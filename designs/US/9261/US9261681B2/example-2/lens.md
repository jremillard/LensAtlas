# Zoom lens, 8 elements, 3.69 to 24.5 mm, f/2.88 to 6.08

- lens: US9261681B2/example-2
- source: US9261681B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 24.5
- f_number: 2.88 to 6.08
- half_field_deg: 41.8 to 8.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.69 to 24.5 mm
at f/2.88 to 6.08, with a half field of 41.8 to 8.99 degrees. The table gives 3 positions.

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
| 1 | 3.69 | 2.88 | 41.8 | 17.3 | 0.83 | 1.01 | 4.94 |
| 2 | 13.34 | 4.48 | 16.2 | 1.66 | 11.2 | 1.55 | 4.52 |
| 3 | 24.5 | 6.08 | 8.99 | 0.5 | 10.16 | 15.79 | 1.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1031.421 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.943 | 2.17 | air | asphere |
| 3 | 9.939 | 1.36 | 2.14352 / 17.8 | element 2 |
| 4 | 17.376 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 6.799 | 1.55 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -453.322 | 0.2 | air | asphere |
| 8 | 7.637 | 0.79 | 1.497 / 81.5 | element 4 |
| 9 | 22.491 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 5.112 | 1.39 | air |  |
| 11 | -27.962 | 1.08 | 1.55332 / 71.7 | element 6 |
| 12 | -5.989 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 28.99 | 0.7 | 1.48749 / 70.2 | element 7 |
| 15 | 9.61 | d15 | air |  |
| 16 | 18.286 | 1.6 | 1.58313 / 59.4 | element 8 |
| 17 | -27.971 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 10945 | -1.78649E-04 | 4.76695E-06 | -5.81082E-08 | 1.63519E-10 |
| 2 | -1.6617 | 6.905E-04 | -8.94445E-06 | 3.7994E-07 | -7.88288E-09 |
| 6 | -0.158905 | -1.80379E-04 | -1.24607E-05 | 2.12461E-06 | -2.53426E-07 |
| 7 | -5620.61 | 5.47945E-04 | -2.95637E-06 | 1.50545E-06 | -2.79103E-07 |
| 12 | 0.265453 | 2.07077E-05 | -1.71189E-05 | -2.30352E-07 | -2.07492E-08 |
| 17 | 7.54993 | 4.81429E-04 | -2.33259E-05 | 8.92141E-07 | -1.64612E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.62 | mm | 0.0225 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.8 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.34 | mm | 0.0534 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.2 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 24.5 | mm | 0.098 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.99 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.8493), `ih_2` (calculated 3.97712), `ih_3` (calculated
  3.99712): the printed height is that without distortion.
