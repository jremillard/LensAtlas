# Zoom lens, 12 elements, 7 to 53.74 mm, f/3.11 to 4.44

- lens: US8149515B2/example-5
- source: US8149515B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 53.74
- f_number: 3.11 to 4.44
- half_field_deg: 29 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with the
same". It has 12 elements and 4 aspheric surfaces. The focal length is 7 to 53.74 mm at f/3.11 to
4.44, with a half field of 29 to 4.13 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7 | 3.11 | 29 | 0.6 | 11.42 | 13.03 | 13.55 | 7.66 |
| 2 | 20.15 | 3.71 | 10.9 | 7.26 | 4.73 | 5.45 | 19.47 | 9.28 |
| 3 | 53.74 | 4.44 | 4.13 | 11.71 | 0.3 | 2.8 | 28.93 | 2.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.94 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 23.137 | 5.05 | 1.5924 / 68.3 | element 2 |
| 3 | -259.356 | 0.05 | air |  |
| 4 | 21.007 | 4.05 | 1.7725 / 49.6 | element 3 |
| 5 | 87.358 | d5 | air |  |
| 6 | 71.299 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 8.213 | 3.67 | air |  |
| 8 | -14.347 | 0.7 | 1.883 / 40.8 | element 5 |
| 9 | 23.448 | 0.05 | air |  |
| 10 | 16.39 | 1.95 | 2.14352 / 17.8 | element 6, asphere |
| 11 | 723.372 | d11 | air |  |
| 12 | infinity | 8.5 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 100 | 1 | 1.834 / 37.2 | element 7 |
| 15 | 39.837 | 2.93 | air |  |
| 16 | 8.475 | 2.8 | 1.651 / 56.2 | element 8, stop, asphere |
| 17 | -199.396 | 1.04 | air |  |
| 18 | 24.325 | 0.7 | 1.8061 / 33.3 | element 9 |
| 19 | 8.059 | 0.62 | air |  |
| 20 | 23.985 | 1.98 | 1.497 / 81.6 | element 10, asphere |
| 21 | -24.828 | d21 | air |  |
| 22 | 13.596 | 2.67 | 1.51633 / 64.1 | element 11, asphere |
| 23 | -38.595 | 0.6 | 1.84666 / 23.8 | element 12 |
| 24 | 1059.708 | d24 | air |  |
| 25 | infinity | 0.31 | 1.54427 / 70.6 |  |
| 26 | infinity | 0.5 | 1.494 / 75 |  |
| 27 | infinity | 0.4 | air |  |
| 28 | infinity | 0.5 | 1.49831 / 65.1 |  |
| 29 | infinity | 0.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.867091 | -2.07518E-05 | 1.42567E-07 | -2.529E-08 | 3.48108E-10 |
| 16 | -0.448898 | -7.59908E-05 | -2.63291E-07 | -8.45311E-09 | 0 |
| 20 | 0.422377 | 3.44407E-06 | 2.43684E-07 | 5.78953E-08 | 0 |
| 22 | 0.122038 | -1.60158E-06 | 2.33052E-06 | -9.37529E-08 | 1.44928E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.22 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.0 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20.15 | mm | 0.0806 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.22 | mm | 0.0101 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.9 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 53.74 | mm | 0.215 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.22 | mm | 0.0269 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.13 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful values** `ih_1` (calculated 3.5966), `ih_3` (calculated 3.96777): the printed height is
  that without distortion.
