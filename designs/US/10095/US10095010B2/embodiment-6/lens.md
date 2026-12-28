# Zoom lens, 18 elements, 8.4 to 126 mm, f/2.8 to 4

- lens: US10095010B2/embodiment-6
- source: US10095010B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.4 to 126
- f_number: 2.8 to 4
- half_field_deg: 37.5 to 3.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 8.4 to 126 mm
at f/2.8 to 4, with a half field of 37.5 to 3.37 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d18 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.4 | 2.8 | 37.5 | 0.61 | 1.54 | 39.32 | 12.91 | 1.9 | 12.7 |
| 2 | 45.6 | 3.64 | 9.23 | 26.92 | 1.03 | 13.52 | 0.93 | 10.26 | 16.33 |
| 3 | 126 | 4 | 3.37 | 38.2 | 2.18 | 1.1 | 0.43 | 12.48 | 14.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.928 | 1.62 | 2.0033 / 28.3 | element 1 |
| 2 | 51.708 | 9.43 | 1.497 / 81.5 | element 2 |
| 3 | -1538.589 | 0.17 | air |  |
| 4 | 56.271 | 4.84 | 1.497 / 81.5 | element 3 |
| 5 | 204.533 | 0.17 | air |  |
| 6 | 55.495 | 3.81 | 1.76385 / 48.5 | element 4 |
| 7 | 229.615 | d7 | air |  |
| 8 | 1072.212 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 12.839 | 3.49 | air |  |
| 10 | 8802.672 | 1.2 | 1.59522 / 67.7 | element 6, asphere |
| 11 | 39.328 | 3.17 | air | asphere |
| 12 | -16.089 | 0.6 | 1.59522 / 67.7 | element 7 |
| 13 | -298.012 | d13 | air |  |
| 14 | 125.068 | 1.59 | 1.92286 / 18.9 | element 8 |
| 15 | -68.622 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 200 | 2 | 1.7725 / 49.6 | element 9 |
| 18 | -200 | d18 | air |  |
| 19 | 17.029 | 4.72 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -132.441 | 4.23 | air | asphere |
| 21 | 124.99 | 0.63 | 1.834 / 37.2 | element 11 |
| 22 | 12.756 | 5.55 | 1.437 / 95.1 | element 12 |
| 23 | -31.824 | 0.57 | air |  |
| 24 | 29.028 | 2 | 1.618 / 63.3 | element 13 |
| 25 | -285.945 | d25 | air |  |
| 26 | -1421.717 | 1.82 | 1.84666 / 23.9 | element 14 |
| 27 | -31.217 | 0.82 | 1.7859 / 44.2 | element 15 |
| 28 | 16.605 | d28 | air |  |
| 29 | 98.806 | 0.7 | 2.00069 / 25.5 | element 16 |
| 30 | 22.514 | 3.51 | 1.48749 / 70.2 | element 17 |
| 31 | -69.07 | 0.17 | air |  |
| 32 | 20.267 | 4.48 | 1.48749 / 70.2 | element 18 |
| 33 | -43.325 | 3.96 | air |  |
| 34 | infinity | 1.8 | 1.51633 / 64.1 |  |
| 35 | infinity | 7.17 | air |  |
| 36 | infinity | 0.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 588791 | 1.02511E-04 | -1.45501E-06 | 7.96028E-09 |
| 11 | 11.7893 | 6.36708E-05 | -1.67337E-06 | 8.7788E-09 |
| 19 | -1.50523 | 3.08137E-05 | 2.01178E-08 | 1.64397E-10 |
| 20 | -241.758 | 1.01897E-05 | 3.99992E-08 | -1.48204E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.37 | mm | 0.0495 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.5 deg, position 1 | 6.45 | mm | 0.129 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 45.6 | mm | 0.182 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.37 | mm | 0.0495 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.23 deg, position 2 | 7.41 | mm | 0.148 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 126 | mm | 0.504 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.37 | mm | 0.063 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.37 deg, position 3 | 7.41 | mm | 0.148 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.74539), `ih_2` (calculated 7.64722), `ih_3` (calculated
  7.60992): the printed height is that without distortion.
