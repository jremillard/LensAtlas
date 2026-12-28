# Zoom lens, 13 elements, 5.18 to 128.96 mm, f/1.65 to 3.71

- lens: US11009677B2/embodiment-7
- source: US11009677B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 128.96
- f_number: 1.65 to 3.71
- half_field_deg: 37.7 to 1.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
zoom lens, and image pickup system". It has 13 elements and 3 aspheric surfaces. The focal length is
5.18 to 128.96 mm at f/1.65 to 3.71, with a half field of 37.7 to 1.78 degrees. The table gives 3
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
| 1 | 5.18 | 1.65 | 37.7 | 0.6 | 33.38 | 8.79 | 2.45 | 2.39 |
| 2 | 41.9 | 3.3 | 5.45 | 26.66 | 7.32 | 3.03 | 7.52 | 3.08 |
| 3 | 128.96 | 3.71 | 1.78 | 33.18 | 0.8 | 0.6 | 2.45 | 10.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.16 | 1.5 | 1.85478 / 24.8 | element 1 |
| 2 | 32.965 | 7.5 | 1.497 / 81.5 | element 2 |
| 3 | -1305.133 | 0.15 | air |  |
| 4 | 34.455 | 4.46 | 1.83481 / 42.7 | element 3 |
| 5 | 135.811 | d5 | air |  |
| 6 | 89.237 | 0.9 | 1.83481 / 42.7 | element 4 |
| 7 | 8.883 | 4.89 | air |  |
| 8 | 142.704 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 38.57 | 1.78 | air |  |
| 10 | -27.066 | 0.65 | 1.7725 / 49.6 | element 6 |
| 11 | 38.265 | 0.15 | air |  |
| 12 | 22.543 | 2.03 | 1.95906 / 17.5 | element 7 |
| 13 | 47210.091 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.894 | 4.71 | 1.58313 / 59.4 | element 8, asphere |
| 16 | 207.513 | 4.82 | air | asphere |
| 17 | 11.19 | 0.6 | 1.85478 / 24.8 | element 9 |
| 18 | 6.022 | 3.58 | 1.48749 / 70.2 | element 10 |
| 19 | 9.804 | 2.58 | air |  |
| 20 | 7.319 | 1.95 | 1.4971 / 81.6 | element 11, asphere |
| 21 | 74.332 | d21 | air | conic |
| 22 | -67.779 | 0.5 | 1.834 / 37.2 | element 12 |
| 23 | 10.823 | d23 | air |  |
| 24 | 15.858 | 2.69 | 1.64769 / 33.8 | element 13 |
| 25 | -22.191 | 2.25 | air |  |
| 26 | infinity | 1.72 | 1.51633 / 64.1 |  |
| 27 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.987665 | 3.94454E-05 | -3.09449E-08 | 2.03771E-09 | -7.24252E-12 |
| 16 | 0 | -3.09846E-06 | 6.81675E-08 | 0 | 0 |
| 20 | -0.94077 | 9.88095E-05 | 7.56724E-06 | -4.15844E-07 | 1.76028E-08 |
| 21 | 240.133 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.38 | mm | 0.0215 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.7 deg, position 1 | 4 | mm | 0.08 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 41.9 | mm | 0.168 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.38 | mm | 0.0215 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.45 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 128.96 | mm | 0.516 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.38 | mm | 0.0645 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.78 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.76743): the printed height is that without distortion.
