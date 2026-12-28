# Zoom lens, 18 elements, 8.55 to 124.4 mm, f/2.85 to 4.6

- lens: US10095010B2/embodiment-1
- source: US10095010B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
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

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.55 | 2.85 | 37.02 | 1.12 | 34.47 | 14.88 | 1.85 | 14.82 |
| 2 | 50.26 | 4.1 | 8.39 | 24.36 | 11.23 | 0.98 | 13.96 | 16.6 |
| 3 | 124.4 | 4.6 | 3.41 | 34.32 | 1.27 | 0.96 | 15.98 | 14.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 203.59 | 1.73 | 1.9165 / 31.6 | element 1 |
| 2 | 46.073 | 6.23 | 1.497 / 81.5 | element 2 |
| 3 | -338.931 | 0.15 | air |  |
| 4 | 65.676 | 2.89 | 1.497 / 81.5 | element 3 |
| 5 | 423.518 | 0.13 | air |  |
| 6 | 45.557 | 3.6 | 1.76385 / 48.5 | element 4 |
| 7 | 352.111 | d7 | air |  |
| 8 | -345.383 | 0.86 | 1.83481 / 42.7 | element 5 |
| 9 | 11.919 | 4.7 | air |  |
| 10 | -58.675 | 0.95 | 1.58313 / 59.5 | element 6, asphere |
| 11 | 26.335 | 2.97 | air | asphere |
| 12 | -17.543 | 0.8 | 1.497 / 81.5 | element 7 |
| 13 | -47.435 | 0.11 | air |  |
| 14 | 79.462 | 1.78 | 1.92286 / 18.9 | element 8 |
| 15 | -64.072 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 17.378 | 4.55 | 1.58313 / 59.5 | element 9, asphere |
| 18 | -59.245 | 3.92 | air | asphere |
| 19 | -214.092 | 0.7 | 1.834 / 37.2 | element 10 |
| 20 | 19.622 | 0.45 | air |  |
| 21 | 26.986 | 3.49 | 1.437 / 95.1 | element 11 |
| 22 | -27.056 | 1.56 | air |  |
| 23 | 18.009 | 0.58 | 1.95375 / 32.3 | element 12 |
| 24 | 12.939 | 3.98 | 1.48749 / 70.2 | element 13 |
| 25 | -71.491 | d25 | air |  |
| 26 | -265.768 | 1.62 | 1.84666 / 23.9 | element 14 |
| 27 | -18.099 | 0.58 | 1.7859 / 44.2 | element 15 |
| 28 | 18.282 | d28 | air |  |
| 29 | 87.178 | 4.77 | 1.48749 / 70.2 | element 16 |
| 30 | -16.724 | 0.77 | 2.00069 / 25.5 | element 17 |
| 31 | -33.542 | 0.17 | air |  |
| 32 | 39.05 | 4.13 | 1.48749 / 70.2 | element 18 |
| 33 | -31.888 | 6.19 | air |  |
| 34 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 35 | infinity | 6.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.18873E-05 | -3.42311E-07 | 1.67887E-09 |
| 11 | 0 | -6.53597E-05 | -2.82787E-07 | 1.83322E-09 |
| 17 | 0 | -1.69513E-05 | -1.67145E-08 | -1.47643E-10 |
| 18 | 0 | 2.01188E-05 | -3.66026E-08 | 3.38763E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.55 | mm | 0.0342 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.02 | mm | 0.0561 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.02 deg, position 1 | 6.45 | mm | 0.129 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 50.26 | mm | 0.201 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.02 | mm | 0.0561 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.39 deg, position 2 | 7.41 | mm | 0.148 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 124.4 | mm | 0.498 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.02 | mm | 0.0622 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.41 deg, position 3 | 7.41 | mm | 0.148 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.74408), `ih_2` (calculated 7.6843), `ih_3` (calculated
  7.65064): the printed height is that without distortion.
