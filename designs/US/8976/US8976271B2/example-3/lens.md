# Zoom lens, 16 elements, 4.62 to 90.27 mm, f/1.66 to 3.5

- lens: US8976271B2/example-3
- source: US8976271B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.62 to 90.27
- f_number: 1.66 to 3.5
- half_field_deg: 33 to 1.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus".
It has 16 elements and one aspheric surface. The focal length is 4.62 to 90.27 mm at f/1.66 to 3.5,
with a half field of 33 to 1.9 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d24 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 4.62 | 1.66 | 33 | 0.75 | 37.82 | 9.89 | 3.63 |
| 2 | 9.71 | 1.88 | 17.16 | 15.65 | 22.92 | 7.94 | 5.57 |
| 3 | 42.94 | 2.69 | 4 | 33.04 | 5.53 | 6.42 | 7.09 |
| 4 | 90.27 | 3.5 | 1.9 | 38.03 | 0.54 | 12.03 | 1.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 295.7 | 2.75 | 1.8061 / 33.3 | element 1 |
| 2 | 54.695 | 12.36 | 1.43875 / 94.9 | element 2 |
| 3 | -164.648 | 0.28 | air |  |
| 4 | 64.541 | 7.9 | 1.43387 / 95.1 | element 3 |
| 5 | -1787.494 | 0.2 | air |  |
| 6 | 41.571 | 6.53 | 1.72916 / 54.7 | element 4 |
| 7 | 121.74 | d7 | air |  |
| 8 | 29.045 | 1.05 | 1.883 / 40.8 | element 5 |
| 9 | 7.595 | 5.1 | air |  |
| 10 | -31.677 | 0.95 | 1.83481 / 42.7 | element 6 |
| 11 | 23.837 | 0.2 | air |  |
| 12 | 15.622 | 2.56 | 1.92286 / 18.9 | element 7 |
| 13 | 162.193 | 0.85 | 1.59282 / 68.6 | element 8 |
| 14 | 56.85 | d14 | air |  |
| 15 | infinity | 0.72 | air | stop |
| 16 | infinity | 6.44 | air |  |
| 17 | 613.295 | 0.8 | 1.83481 / 42.7 | element 9 |
| 18 | 17.223 | 2.69 | 1.80518 / 25.4 | element 10 |
| 19 | -104.938 | 0.2 | air |  |
| 20 | -251.445 | 4.03 | 1.58313 / 59.4 | element 11, asphere |
| 21 | -10.187 | 0.85 | 1.762 / 40.1 | element 12 |
| 22 | 33.709 | 0.2 | air |  |
| 23 | 29.883 | 3.3 | 1.62299 / 58.2 | element 13 |
| 24 | -21.973 | d24 | air |  |
| 25 | 96.299 | 1.86 | 1.6968 / 55.5 | element 14 |
| 26 | -50.732 | 0.2 | air |  |
| 27 | 33.997 | 0.85 | 1.84666 / 23.9 | element 15 |
| 28 | 13.453 | 4.33 | 1.6968 / 55.5 | element 16 |
| 29 | -109.01 | d29 | air |  |
| 30 | infinity | 0.8 | 1.5242 / 60 |  |
| 31 | infinity | 2.43 | 1.544 / 70 |  |
| 32 | infinity | 1.5 | air |  |
| 33 | infinity | 20 | 1.58913 / 61.1 |  |
| 34 | infinity | 0.5 | 1.5 / 60 |  |
| 35 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | -1.27123 | -1.25967E-06 | 3.75341E-09 | -3.08875E-09 | 5.88552E-11 | 4.97575E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.62 | mm | 0.0185 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.0 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.71 | mm | 0.0388 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.16 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 42.94 | mm | 0.172 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.0 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 90.27 | mm | 0.361 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.9 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.25148), `ih_2` (calculated 3.22817): the printed height
  is that without distortion.
