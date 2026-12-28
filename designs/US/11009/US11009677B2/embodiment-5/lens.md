# Zoom lens, 13 elements, 5.3 to 116.24 mm, f/1.65 to 3.71

- lens: US11009677B2/embodiment-5
- source: US11009677B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 116.24
- f_number: 1.65 to 3.71
- half_field_deg: 37.02 to 1.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
zoom lens, and image pickup system". It has 13 elements and 3 aspheric surfaces. The focal length is
5.3 to 116.24 mm at f/1.65 to 3.71, with a half field of 37.02 to 1.97 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 1.65 | 37.02 | 0.6 | 32.91 | 7.4 | 2.28 | 2.59 |
| 2 | 42.11 | 3.3 | 5.43 | 26.29 | 7.22 | 1.99 | 7.39 | 2.88 |
| 3 | 116.24 | 3.71 | 1.97 | 32.72 | 0.8 | 0.6 | 2.18 | 9.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.793 | 1.5 | 1.85478 / 24.8 | element 1 |
| 2 | 32.157 | 7.07 | 1.497 / 81.5 | element 2 |
| 3 | 8505.273 | 0.15 | air |  |
| 4 | 34.163 | 4.35 | 1.83481 / 42.7 | element 3 |
| 5 | 135.413 | d5 | air |  |
| 6 | 75.847 | 0.9 | 1.91082 / 35.3 | element 4 |
| 7 | 8.994 | 5.22 | air |  |
| 8 | -97.809 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 66.752 | 1.46 | air |  |
| 10 | -28.734 | 0.65 | 1.7725 / 49.6 | element 6 |
| 11 | 40.867 | 0.15 | air |  |
| 12 | 24.68 | 2.2 | 1.95906 / 17.5 | element 7 |
| 13 | -138.158 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 11.179 | 5.44 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 71.548 | 4.97 | air | asphere |
| 17 | 18.513 | 0.6 | 1.85478 / 24.8 | element 9 |
| 18 | 6.163 | 3.1 | 1.48749 / 70.2 | element 10 |
| 19 | 12.264 | 0.86 | air |  |
| 20 | 7.247 | 2.77 | 1.58313 / 59.4 | element 11, asphere |
| 21 | 274.136 | d21 | air | conic |
| 22 | -73.757 | 0.5 | 1.83481 / 42.7 | element 12 |
| 23 | 11.592 | d23 | air |  |
| 24 | 15.883 | 2.59 | 1.60342 / 38 | element 13 |
| 25 | -22.174 | 3.16 | air |  |
| 26 | infinity | 1.72 | 1.514 / 70 |  |
| 27 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.00022 | 3.53051E-05 | -1.5645E-08 | 1.22554E-09 | 2.84487E-12 |
| 16 | 0 | -3.97087E-05 | 3.01712E-07 | 0 | 0 |
| 20 | -1.01598 | -2.00732E-05 | 5.16624E-06 | -2.87861E-07 | 7.18814E-09 |
| 21 | -4933.94 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.02 deg, position 1 | 4 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 42.11 | mm | 0.168 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.43 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 116.24 | mm | 0.465 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.3 | mm | 0.0581 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.97 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.76574): the printed height is that without distortion.
