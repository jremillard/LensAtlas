# Zoom lens, 8 elements, 3.69 to 17.48 mm, f/2.64 to 6.06

- lens: US9261681B2/example-5
- source: US9261681B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 17.48
- f_number: 2.64 to 6.06
- half_field_deg: 41.81 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.69 to 17.48 mm
at f/2.64 to 6.06, with a half field of 41.81 to 12.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 3.69 | 2.64 | 41.81 | 16.76 | 1.13 | 1.57 |
| 2 | 11 | 4.28 | 19.41 | 2.55 | 7.81 | 2.79 |
| 3 | 17.48 | 6.06 | 12.5 | 0.66 | 7.6 | 10.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7931.707 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.748 | 2.4 | air | asphere |
| 3 | 10.263 | 1.84 | 2.00272 / 19.3 | element 2 |
| 4 | 22.75 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 5.976 | 1.04 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -520.452 | 0.2 | air | asphere |
| 8 | 8.017 | 0.99 | 1.48749 / 70.2 | element 4 |
| 9 | 21.895 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 4.666 | 1.1 | air |  |
| 11 | -48.434 | 1.17 | 1.497 / 81.6 | element 6 |
| 12 | -6.327 | 0.5 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 20.015 | 0.7 | 1.55332 / 71.7 | element 7 |
| 15 | 9.415 | d15 | air | asphere |
| 16 | 41.575 | 1.7 | 1.6935 / 53.2 | element 8 |
| 17 | -16.392 | 3.7 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -266164000 | -1.46064E-04 | 2.06002E-06 | -2.40403E-08 | 8.95462E-11 |
| 2 | -1.66859 | 8.20033E-04 | -1.36456E-05 | 2.16098E-07 | -2.91151E-09 |
| 6 | -0.158098 | -1.99139E-04 | -1.27164E-05 | 5.10984E-07 | -2.37163E-07 |
| 7 | 26462.8 | 5.29524E-04 | -4.85648E-06 | -2.0155E-06 | -4.68416E-08 |
| 15 | 0.93013 | -7.71205E-05 | 1.15354E-05 | 1.65565E-07 | -4.80658E-08 |
| 17 | 1.15001 | 3.64953E-04 | -1.87223E-05 | 4.07414E-07 | -2.90444E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.81 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.41 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.48 | mm | 0.0699 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.5 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.85747), `ih_2` (calculated 3.96299): the printed height
  is that without distortion.
