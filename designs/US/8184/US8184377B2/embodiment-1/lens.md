# Zoom lens, 11 elements, 5.15 to 137.95 mm, f/2.87 to 5.76

- lens: US8184377B2/embodiment-1
- source: US8184377B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.15 to 137.95
- f_number: 2.87 to 5.76
- half_field_deg: 37.9 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.15 to 137.95
mm at f/2.87 to 5.76, with a half field of 37.9 to 1.6 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 37.9 | 0.78 | 31.79 | 10.87 | 2.59 | 5.68 | 9.15 |
| 2 | 8.68 | 3.56 | 24.9 | 6.37 | 22.02 | 4.78 | 4.26 | 6.01 | 11.5 |
| 3 | 26.98 | 4.75 | 8.16 | 31.22 | 10.64 | 1.08 | 6.26 | 4.38 | 19.92 |
| 4 | 137.95 | 5.76 | 1.6 | 57.27 | 2.46 | 0.8 | 8.71 | 18.2 | 9.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.799 | 1.6 | 1.8061 / 33.3 | element 1 |
| 2 | 49.556 | 4.62 | 1.497 / 81.5 | element 2 |
| 3 | -194.668 | 0.18 | air |  |
| 4 | 42.248 | 3 | 1.60311 / 60.6 | element 3 |
| 5 | 133.383 | d5 | air |  |
| 6 | 84.974 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.369 | 4.26 | air |  |
| 8 | -24.608 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 58.741 | 0.22 | air |  |
| 10 | 18.926 | 2.07 | 1.94595 / 18 | element 6 |
| 11 | 102.403 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.353 | 2.8 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -109.462 | 2.9 | air | asphere |
| 15 | 23.498 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 9.54 | 0.66 | air |  |
| 17 | 18.598 | 1.97 | 1.48749 / 70.2 | element 9 |
| 18 | -25.104 | d18 | air |  |
| 19 | 782.644 | 0.7 | 1.48749 / 70.2 | element 10 |
| 20 | 24.65 | d20 | air |  |
| 21 | 17.657 | 1.65 | 1.48749 / 70.2 | element 11 |
| 22 | -1178.697 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0.551145 | -1.38948E-04 | -8.42963E-07 | -1.89369E-08 |
| 14 | -10.0023 | 4.54336E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.18 | mm | 0.0407 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.9 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.68 | mm | 0.0347 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.52 | mm | 0.0501 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 26.98 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 20.94 | mm | 0.0838 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 137.95 | mm | 0.552 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.73 | mm | 0.069 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
