# Zoom lens, 16 elements, 3.38 to 274 mm, f/3.5 to 6.81

- lens: US9946054B2/example-4
- source: US9946054B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.38 to 274
- f_number: 3.5 to 6.81
- half_field_deg: 40.92 to 0.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 2 aspheric surfaces. The focal length is 3.38 to 274 mm
at f/3.5 to 6.81, with a half field of 40.92 to 0.81 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.38 | 3.5 | 40.92 | 0.59 | 32.52 | 15.12 | 1.68 | 4.53 | 9 |
| 2 | 30.43 | 5.7 | 7.26 | 51.96 | 2.17 | 9.21 | 12.94 | 16.74 | 12.67 |
| 3 | 274 | 6.81 | 0.81 | 84.48 | 0.62 | 0.46 | 21.62 | 20.21 | 6.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.767 | 1.5 | 1.8061 / 33.3 | element 1 |
| 2 | 60.513 | 1.3 | air |  |
| 3 | 81.836 | 1.48 | 1.883 / 40.8 | element 2 |
| 4 | 65.177 | 4.6 | 1.497 / 81.5 | element 3 |
| 5 | 3036.621 | 0.05 | air |  |
| 6 | 49.663 | 4.7 | 1.43875 / 94.9 | element 4 |
| 7 | 597.822 | d7 | air |  |
| 8 | 253.729 | 0.69 | 1.83481 / 42.7 | element 5 |
| 9 | 8.113 | 4.4 | air |  |
| 10 | -38.015 | 0.55 | 1.804 / 46.6 | element 6 |
| 11 | 355.34 | 1.6 | air |  |
| 12 | -15.804 | 0.55 | 1.83481 / 42.7 | element 7 |
| 13 | -58.04 | 0.05 | air |  |
| 14 | 43.043 | 1.71 | 1.95906 / 17.5 | element 8 |
| 15 | -52.459 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 10.449 | 2.68 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -204.427 | 2.29 | air | asphere |
| 19 | 26.739 | 0.5 | 1.7725 / 49.6 | element 10 |
| 20 | 9.886 | 0.45 | air |  |
| 21 | 12.272 | 0.5 | 1.80518 / 25.4 | element 11 |
| 22 | 8.791 | 3.68 | 1.497 / 81.5 | element 12 |
| 23 | -19.72 | d23 | air |  |
| 24 | -77.639 | 0.35 | 1.7725 / 49.6 | element 13 |
| 25 | 10.497 | 1.34 | 1.68893 / 31.1 | element 14 |
| 26 | 35.854 | d26 | air |  |
| 27 | 22.185 | 2.8 | 1.65844 / 50.9 | element 15 |
| 28 | -16.54 | 0.46 | 1.95906 / 17.5 | element 16 |
| 29 | -28.438 | d29 | air |  |
| 30 | infinity | 1 | 1.51633 / 64.1 |  |
| 31 | infinity | 1.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -4.37613E-05 | 1.04659E-06 | -3.85362E-08 |
| 18 | 0 | 8.26959E-05 | 1.06108E-06 | -4.27977E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.38 | mm | 0.0135 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.06 | mm | 0.0442 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.92 deg, position 1 | 2.93 | mm | 0.0586 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 30.43 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.73 | mm | 0.0589 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.26 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 274 | mm | 1.1 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.1 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.81 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.38064): the printed height is that without distortion.
