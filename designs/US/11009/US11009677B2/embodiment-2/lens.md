# Zoom lens, 12 elements, 5.39 to 118.16 mm, f/1.65 to 3.71

- lens: US11009677B2/embodiment-2
- source: US11009677B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.39 to 118.16
- f_number: 1.65 to 3.71
- half_field_deg: 36.57 to 1.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
zoom lens, and image pickup system". It has 12 elements and 3 aspheric surfaces. The focal length is
5.39 to 118.16 mm at f/1.65 to 3.71, with a half field of 36.57 to 1.94 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.39 | 1.65 | 36.57 | 0.6 | 31.67 | 9.65 | 3.57 | 2.29 |
| 2 | 43.23 | 3.3 | 5.29 | 25.3 | 6.97 | 2.73 | 7.03 | 5.76 |
| 3 | 118.16 | 3.71 | 1.94 | 31.47 | 0.8 | 0.6 | 2.07 | 12.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.717 | 1.5 | 1.85478 / 24.8 | element 1 |
| 2 | 31.451 | 6.89 | 1.497 / 81.5 | element 2 |
| 3 | 1480.51 | 0.15 | air |  |
| 4 | 33.545 | 3.97 | 1.83481 / 42.7 | element 3 |
| 5 | 132.663 | d5 | air |  |
| 6 | 92.439 | 0.9 | 1.91082 / 35.3 | element 4 |
| 7 | 9.719 | 4.33 | air |  |
| 8 | 73.769 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 29.961 | 2.13 | air |  |
| 10 | -31.016 | 0.65 | 1.7725 / 49.6 | element 6 |
| 11 | 36.763 | 0.15 | air |  |
| 12 | 23.025 | 2.29 | 1.95906 / 17.5 | element 7 |
| 13 | -276.989 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.75 | 4.6 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 162.416 | 4.16 | air |  |
| 17 | 8.245 | 0.6 | 1.95906 / 17.5 | element 9 |
| 18 | 5.459 | 3.74 | air |  |
| 19 | 12.432 | 3.42 | 1.4971 / 81.6 | element 10, asphere |
| 20 | -15.114 | d20 | air | asphere |
| 21 | -36.382 | 0.5 | 1.95375 / 32.3 | element 11 |
| 22 | 15.181 | d22 | air |  |
| 23 | 21.28 | 2.12 | 2.001 / 29.1 | element 12 |
| 24 | -37.495 | 2.56 | air |  |
| 25 | infinity | 1.72 | 1.51633 / 64.1 |  |
| 26 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.79983 | 1.1585E-04 | -3.23593E-07 | 2.93014E-09 | -2.76487E-11 |
| 19 | 1.65429 | -3.56963E-04 | -2.79414E-06 | -2.66105E-07 | 0 |
| 20 | 0 | -3.96599E-04 | -4.34069E-06 | -1.59031E-07 | -2.63324E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.39 | mm | 0.0216 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.7 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.57 deg, position 1 | 4 | mm | 0.08 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 43.23 | mm | 0.173 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.7 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.29 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 118.16 | mm | 0.473 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.7 | mm | 0.0591 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.94 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.76028): the printed height is that without distortion.
