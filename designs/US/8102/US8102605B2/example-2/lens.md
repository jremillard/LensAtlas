# Zoom lens, 11 elements, 5.3 to 25.46 mm, f/2.88 to 5.15

- lens: US8102605B2/example-2
- source: US8102605B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 25.46
- f_number: 2.88 to 5.15
- half_field_deg: 41.24 to 10.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.3 to 25.46 mm
at f/2.88 to 5.15, with a half field of 41.24 to 10.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 2.88 | 41.24 | 0.3 | 15.82 | 0.83 | 7.8 |
| 2 | 11.01 | 3.8 | 22.89 | 5.17 | 5.78 | 2.77 | 11.8 |
| 3 | 25.46 | 5.15 | 10.35 | 16.05 | 2.79 | 16.79 | 10.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.811 | 1.2 | 2.14352 / 23 | element 1 |
| 2 | 19.27 | 4.01 | 1.7725 / 49.6 | element 2 |
| 3 | 66.677 | d3 | air |  |
| 4 | 34.364 | 0.95 | 1.883 / 40.8 | element 3 |
| 5 | 7.406 | 3.3 | air |  |
| 6 | 42.34 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 10.36 | 2.7 | air |  |
| 8 | -32.418 | 0.8 | 1.804 / 46.6 | element 5 |
| 9 | 216.555 | 0.2 | air |  |
| 10 | 18.19 | 1.8 | 1.94595 / 18 | element 6 |
| 11 | 258.918 | d11 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 9.022 | 2.2 | 1.57135 / 53 | element 7, asphere |
| 14 | -23.672 | 0.2 | air | asphere |
| 15 | 7.989 | 2.4 | 1.48749 / 70.2 | element 8 |
| 16 | 34.505 | 0.7 | 2.00069 / 25.5 | element 9 |
| 17 | 6.376 | 1.46 | air |  |
| 18 | -23.541 | 1.2 | 1.48749 / 70.2 | element 10 |
| 19 | -8.88 | 0.5 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 13.348 | 2 | 1.48749 / 70.2 | element 11 |
| 22 | 112.18 | d22 | air |  |
| 23 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.6 | air |  |
| 25 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 1.71688 | -6.19283E-04 | -1.41082E-05 | -1.16883E-06 |
| 14 | 8.22852 | 4.71779E-05 | -1.1115E-05 | -7.17419E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.75 | mm | 0.039 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.24 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.01 | mm | 0.044 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.75 | mm | 0.055 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.89 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 25.46 | mm | 0.102 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.11 | mm | 0.0484 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.35 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 4.1516), `ih_2` (calculated 4.51291): the printed height is
  that without distortion.
