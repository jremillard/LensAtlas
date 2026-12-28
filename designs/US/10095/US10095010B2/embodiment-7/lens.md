# Zoom lens, 18 elements, 8.55 to 124.4 mm, f/2.85 to 4.6

- lens: US10095010B2/embodiment-7
- source: US10095010B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.55 to 124.4
- f_number: 2.85 to 4.6
- half_field_deg: 37.02 to 3.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 8.55 to 124.4
mm at f/2.85 to 4.6, with a half field of 37.02 to 3.41 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d9 | d15 | d16 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.55 | 2.85 | 37.02 | 1.19 | 4.63 | 34.47 | 15.44 | 1.89 | 16.85 |
| 2 | 51.17 | 4.1 | 8.24 | 24.42 | 4.1 | 11.78 | 0.96 | 15.28 | 17.94 |
| 3 | 124.4 | 4.6 | 3.41 | 34.37 | 4.58 | 1.33 | 1.6 | 16.61 | 15.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240.713 | 1.73 | 1.9165 / 31.6 | element 1 |
| 2 | 48.058 | 6.58 | 1.497 / 81.5 | element 2 |
| 3 | -246.255 | 0.15 | air |  |
| 4 | 64.354 | 2.96 | 1.497 / 81.5 | element 3 |
| 5 | 469.898 | 0.13 | air |  |
| 6 | 45.952 | 3.46 | 1.76385 / 48.5 | element 4 |
| 7 | 309.726 | d7 | air |  |
| 8 | -342.04 | 0.86 | 1.83481 / 42.7 | element 5 |
| 9 | 12.458 | d9 | air |  |
| 10 | -50.637 | 0.95 | 1.58313 / 59.4 | element 6, asphere |
| 11 | 22.44 | 3.26 | air | asphere |
| 12 | -16.993 | 0.8 | 1.43875 / 94.9 | element 7 |
| 13 | -39.77 | 0.2 | air |  |
| 14 | 77.241 | 1.66 | 1.92286 / 18.9 | element 8 |
| 15 | -71.793 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 18.102 | 5.2 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -74.367 | 3.77 | air | asphere |
| 19 | -234.951 | 0.7 | 1.834 / 37.2 | element 10 |
| 20 | 21.418 | 0.5 | air |  |
| 21 | 31.249 | 3.24 | 1.43875 / 94.9 | element 11 |
| 22 | -27.334 | 0.8 | air |  |
| 23 | 19.127 | 0.58 | 1.95375 / 32.3 | element 12 |
| 24 | 13.665 | 4.37 | 1.48749 / 70.2 | element 13 |
| 25 | -68.8 | d25 | air |  |
| 26 | -183.788 | 2.07 | 1.84666 / 23.8 | element 14 |
| 27 | -18.352 | 0.58 | 1.7859 / 44.2 | element 15 |
| 28 | 21.968 | d28 | air |  |
| 29 | 85.026 | 4.86 | 1.48749 / 70.2 | element 16 |
| 30 | -16.784 | 0.77 | 2.00069 / 25.5 | element 17 |
| 31 | -35.612 | 0.17 | air |  |
| 32 | 35.25 | 4.1 | 1.48749 / 70.2 | element 18 |
| 33 | -36.01 | 6.42 | air |  |
| 34 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 35 | infinity | 6.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -5.53243E-05 | 1.26334E-07 | -2.7748E-10 |
| 11 | 0 | -9.06653E-05 | 2.16446E-07 | -2.42033E-10 |
| 17 | 0 | -1.19873E-05 | -4.62399E-08 | 1.65891E-10 |
| 18 | 0 | 1.98778E-05 | -6.34399E-08 | 3.26625E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.55 | mm | 0.0342 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.24 | mm | 0.057 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.02 deg, position 1 | 6.45 | mm | 0.129 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 51.17 | mm | 0.205 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.24 | mm | 0.057 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.24 deg, position 2 | 7.41 | mm | 0.148 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 124.4 | mm | 0.498 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.24 | mm | 0.0622 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.41 deg, position 3 | 7.41 | mm | 0.148 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.7343), `ih_2` (calculated 7.67245), `ih_3` (calculated
  7.63718): the printed height is that without distortion.
