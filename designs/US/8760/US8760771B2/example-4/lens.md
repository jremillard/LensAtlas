# Zoom lens, 17 elements, 18.6 to 103.95 mm, f/3.6 to 5.88

- lens: US8760771B2/example-4
- source: US8760771B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 103.95
- f_number: 3.6 to 5.88
- half_field_deg: 36.29 to 7.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and one aspheric surface. The focal length is 18.6 to 103.95 mm at
f/3.6 to 5.88, with a half field of 36.29 to 7.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | 36.29 | 0.9 | 31.63 | 3.12 | 5.45 | 35.642119 |
| 2 | 50 | 5.09 | 15.28 | 24 | 7.05 | 4.63 | 3.94 | 56.344158 |
| 3 | 103.95 | 5.88 | 7.49 | 48.93 | 1.5 | 7.52 | 1.05 | 67.19968 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | air |  |
| 2 | 127.922 | 2 | 1.84666 / 23.8 | element 1 |
| 3 | 76.612 | 6.62 | 1.497 / 81.5 | element 2 |
| 4 | 1483.135 | 0.15 | air |  |
| 5 | 66.859 | 5.86 | 1.60738 / 56.8 | element 3 |
| 6 | 325.08 | d6 | air |  |
| 7 | 79.3 | 1.45 | 1.91082 / 35.3 | element 4 |
| 8 | 15.595 | 8.1 | air |  |
| 9 | -84.291 | 1.2 | 1.83481 / 42.7 | element 5 |
| 10 | 42.66 | 1.31 | air |  |
| 11 | 30.665 | 6.6 | 1.84666 / 23.8 | element 6 |
| 12 | -61.686 | 1.1 | 1.7725 / 49.6 | element 7 |
| 13 | 413.544 | d13 | air |  |
| 14 | 55.003 | 1.64 | 1.80518 / 25.4 | element 8 |
| 15 | 1371.106 | d15 | air |  |
| 16 | -38.056 | 0.7 | 1.90366 / 31.3 | element 9 |
| 17 | -408.051 | d17 | air |  |
| 18 | 23.61 | 3.66 | 1.60311 / 60.6 | element 10 |
| 19 | -91.277 | 1.17 | air |  |
| 20 | infinity | 2 | air | stop |
| 21 | 26.328 | 5.54 | 1.60311 / 60.6 | element 11 |
| 22 | -23.088 | 0.75 | 1.8 / 29.8 | element 12 |
| 23 | -67.471 | 0.99 | air |  |
| 24 | -65.002 | 0.7 | 1.7495 / 35.3 | element 13 |
| 25 | 15.384 | 1.91 | 1.7725 / 49.6 | element 14 |
| 26 | 22.891 | 1.68 | air |  |
| 27 | 335.732 | 3.52 | 1.6668 / 33 | element 15 |
| 28 | -9.868 | 0.8 | 1.72047 / 34.7 | element 16 |
| 29 | 630.852 | 0.15 | air |  |
| 30 | 27.288 | 2.71 | 1.854 / 40.4 | element 17 |
| 31 | 110.032 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 31 | 0 | 2.99992E-05 | -4.29579E-08 | 2.4214E-09 | -2.39016E-11 | -6.58966E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.64 | mm | 0.143 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.29 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.33 | mm | 0.225 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.28 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 103.95 | mm | 0.416 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.17 | mm | 0.269 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.49 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.9606), `ih_2` (calculated 13.944), `ih_3` (calculated
  14.0459): the printed height is that without distortion.
