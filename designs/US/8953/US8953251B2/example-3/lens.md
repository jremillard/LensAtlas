# Zoom lens, 13 elements, 5.17 to 57.82 mm, f/3.41 to 5.77

- lens: US8953251B2/example-3
- source: US8953251B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 57.82
- f_number: 3.41 to 5.77
- half_field_deg: 33.09 to 3.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 5.17 to 57.82 mm at
f/3.41 to 5.77, with a half field of 33.09 to 3.83 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.41 | 33.09 | 0.44 | 5.44 | 16.2 | 3.13 | 7.53 | 6.09 |
| 2 | 13.78 | 4.89 | 15.7 | 5.04 | 4.72 | 4.23 | 15.1 | 7.08 | 6.53 |
| 3 | 57.82 | 5.77 | 3.83 | 17.84 | 0.74 | 1.85 | 17.48 | 10.43 | 3.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.333 | 0.88 | 1.84666 / 23.9 | element 1 |
| 2 | 20.393 | 4.38 | 1.48749 / 70.2 | element 2 |
| 3 | 270.389 | 0.06 | air |  |
| 4 | 22.406 | 2.63 | 1.7725 / 49.6 | element 3 |
| 5 | 121.516 | d5 | air |  |
| 6 | 81.75 | 0.88 | 1.85135 / 40.1 | element 4 |
| 7 | 5.63 | 3.5 | air | asphere |
| 8 | -14.052 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 62.414 | 0.19 | air |  |
| 10 | 15.831 | 1.88 | 1.95906 / 17.5 | element 6 |
| 11 | -85.235 | d11 | air |  |
| 12 | -119.71 | 0.5 | 1.48749 / 70.2 | element 7 |
| 13 | 52.711 | 0.63 | air |  |
| 14 | infinity | 7.75 | 1.834 / 37.2 |  |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 0.13 | air | stop |
| 17 | 8.125 | 2.38 | 1.76802 / 49.2 | element 8, asphere |
| 18 | -339.468 | 0.19 | air | asphere |
| 19 | 10.87 | 0.63 | 1.90366 / 31.3 | element 9 |
| 20 | 6.175 | 1.75 | air |  |
| 21 | 603.604 | 3.25 | 1.58313 / 59.4 | element 10, asphere |
| 22 | -4.803 | 0.5 | 1.834 / 37.2 | element 11 |
| 23 | -11.166 | 0.75 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | -29.905 | 0.5 | 1.883 / 40.8 | element 12 |
| 26 | -226.086 | d26 | air |  |
| 27 | 13.651 | 2.63 | 1.48749 / 70.2 | element 13 |
| 28 | -42.986 | d28 | air |  |
| 29 | infinity | 0.38 | 1.51633 / 64.1 |  |
| 30 | infinity | 1.63 | air |  |
| 31 | infinity | 0.63 | 1.51633 / 64.1 |  |
| 32 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.00217063 | -4.2755E-05 | 7.68348E-06 | -4.89239E-07 | 1.51359E-08 |
| 17 | 0.0662493 | -2.27638E-04 | 3.94832E-07 | -1.54196E-07 | -5.44903E-09 |
| 18 | 0 | -4.3892E-05 | 4.64653E-06 | -4.11975E-07 | 0 |
| 21 | 0 | 2.41988E-04 | 9.0858E-06 | 7.24863E-08 | 5.86327E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.09 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 13.78 | mm | 0.0551 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.7 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 57.82 | mm | 0.231 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.83 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_1` (calculated 0.434532), `bf_2` (calculated 0.392639), `bf_3` (calculated
  0.313345): printed BF 0.50 is just the last tabulated spacing to the image plane, not a computed
  paraxial focus, which lies short of it at this position.
- **Doubtful values** `ih_1` (calculated 2.98964), `ih_2` (calculated 3.76168): the printed height
  is that without distortion.
