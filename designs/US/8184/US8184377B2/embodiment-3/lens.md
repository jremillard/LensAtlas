# Zoom lens, 12 elements, 3.85 to 114.99 mm, f/2.87 to 5.76

- lens: US8184377B2/embodiment-3
- source: US8184377B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 3.85 to 114.99
- f_number: 2.87 to 5.76
- half_field_deg: 45.7 to 1.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 3.85 to 114.99
mm at f/2.87 to 5.76, with a half field of 45.7 to 1.93 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.85 | 2.87 | 45.7 | 0.78 | 37.08 | 5.42 | 1.95 | 1.63 | 7.81 |
| 2 | 7.4 | 3.78 | 28.4 | 4.47 | 21.57 | 1.25 | 2.03 | 6.1 | 9.55 |
| 3 | 21.13 | 4.65 | 10.3 | 26.76 | 7.65 | 2.59 | 2.03 | 11.34 | 15.37 |
| 4 | 114.99 | 5.76 | 1.93 | 53.64 | 1.59 | 1.34 | 2.06 | 24.09 | 8.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.548 | 1.4 | 2.00069 / 25.5 | element 1 |
| 2 | 48.163 | 4.93 | 1.497 / 81.5 | element 2 |
| 3 | 46140.146 | 0.15 | air |  |
| 4 | 47.433 | 3.21 | 1.7725 / 49.6 | element 3 |
| 5 | 153.622 | d5 | air |  |
| 6 | 180.621 | 1.1 | 1.883 / 40.8 | element 4 |
| 7 | 9.363 | 4.17 | air |  |
| 8 | 77.921 | 1 | 1.8596 / 40.4 | element 5 |
| 9 | 10.888 | 2.59 | air | asphere |
| 10 | 18.975 | 2.23 | 1.94595 / 18 | element 6 |
| 11 | 105.9 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.739 | 2.9 | 1.58313 / 59.4 | element 7, asphere |
| 14 | 19.349 | 3.62 | air | asphere |
| 15 | 16.658 | 0.7 | 1.80518 / 25.4 | element 8 |
| 16 | 7.512 | 0.22 | air |  |
| 17 | 8.191 | 2.59 | 1.48749 / 70.2 | element 9 |
| 18 | -9.227 | d18 | air |  |
| 19 | -7.147 | 0.55 | 1.7725 / 49.6 | element 10 |
| 20 | -22.848 | 1 | 1.48749 / 70.2 | element 11 |
| 21 | -16.607 | d21 | air |  |
| 22 | 29.15 | 1.7 | 1.48749 / 70.2 | element 12 |
| 23 | -37.23 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | -0.888155 | -5.86626E-05 | -2.32149E-07 | -3.41828E-09 |
| 13 | -0.216367 | -6.54315E-06 | 2.96112E-07 | -2.57814E-08 |
| 14 | -10.0023 | 3.61034E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.85 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.13 | mm | 0.0365 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.7 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 7.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.88 | mm | 0.0435 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.13 | mm | 0.0845 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.7 | mm | 0.0668 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 114.99 | mm | 0.46 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 9.94 | mm | 0.0575 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
