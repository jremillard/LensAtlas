# Zoom lens, 13 elements, 3.8 to 38 mm, f/1.8 to 3

- lens: US9081170B2/example-1
- source: US9081170B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 38
- f_number: 1.8 to 3
- half_field_deg: 38.29 to 4.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 3.8 to 38 mm at
f/1.8 to 3, with a half field of 38.29 to 4.49 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.8 | 1.8 | 38.29 | 0.75 | 23.58 | 10.21 | 1.01 | 3.57 | 4.94 |
| 2 | 9.64 | 2.69 | 17.36 | 10.79 | 13.54 | 6.82 | 4.39 | 6.19 | 2.32 |
| 3 | 38 | 3 | 4.49 | 21.83 | 2.5 | 2.3 | 8.92 | 4.88 | 3.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.289 | 1.35 | 1.84666 / 23.9 | element 1 |
| 2 | 29.899 | 4.25 | 1.60311 / 60.6 | element 2 |
| 3 | 2700.072 | 0.18 | air |  |
| 4 | 27.376 | 2.59 | 1.7725 / 49.6 | element 3 |
| 5 | 88.653 | d5 | air |  |
| 6 | -8490.837 | 0.8 | 1.85135 / 40.1 | element 4 |
| 7 | 7.098 | 3.38 | air | asphere |
| 8 | -16.926 | 0.55 | 1.6968 / 55.5 | element 5 |
| 9 | 30.226 | 0.43 | air |  |
| 10 | 18.25 | 1.65 | 1.94595 / 18 | element 6 |
| 11 | 503.407 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.793 | 4.32 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -26.668 | 1.35 | air | asphere |
| 15 | 83.519 | 0.55 | 1.76182 / 26.5 | element 8 |
| 16 | 8.613 | 0.51 | air |  |
| 17 | 10.71 | 3.14 | 1.59282 / 68.6 | element 9 |
| 18 | -17.404 | d18 | air |  |
| 19 | -24.9 | 1.39 | 1.92286 / 18.9 | element 10 |
| 20 | -10.987 | 0.65 | 1.6968 / 55.5 | element 11 |
| 21 | 13.484 | d21 | air |  |
| 22 | 12.181 | 0.5 | 1.92286 / 18.9 | element 12 |
| 23 | 6.704 | 3.1 | 1.7725 / 49.6 | element 13 |
| 24 | -48.434 | d24 | air |  |
| 25 | infinity | 2.38 | 1.51633 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.215687 | 2.09137E-05 | 1.80348E-06 | 4.17042E-09 |
| 13 | -0.428454 | -2.70765E-05 | 1.26975E-06 | -3.53158E-09 |
| 14 | 10.0711 | 2.66707E-04 | 1.24774E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.51 | mm | 0.03 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.29 deg, position 1 | 2.55 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.64 | mm | 0.0386 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.89 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 38 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
