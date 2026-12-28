# Zoom lens, 11 elements, 18.58 to 53.38 mm, f/3.64 to 5.29

- lens: US11073684B2/data-4
- source: US11073684B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.58 to 53.38
- f_number: 3.64 to 5.29
- half_field_deg: 28.28 to 10.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 18.58 to 53.38
mm at f/3.64 to 5.29, with a half field of 28.28 to 10.61 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.58 | 3.64 | 28.28 | 1.1 | 13.62 | 3.76 | 7.27 | 18.85 |
| 2 | 28.13 | 4.15 | 19.57 | 11.98 | 7.35 | 3.2 | 8.05 | 25.06 |
| 3 | 53.38 | 5.29 | 10.61 | 27.44 | 0.82 | 1.1 | 9.93 | 41.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1.48 | 1.84666 / 23.8 | element 1 |
| 2 | 41.418 | 4.76 | 1.713 / 53.9 | element 2 |
| 3 | 203.27 | d3 | air |  |
| 4 | 36.287 | 1 | 1.95375 / 32.3 | element 3 |
| 5 | 9.913 | 4.91 | air |  |
| 6 | -42.835 | 1.1 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 37.51 | 0.1 | air |  |
| 8 | 20.227 | 2.84 | 1.92286 / 20.9 | element 5 |
| 9 | -4006.687 | d9 | air |  |
| 10 | infinity | 1.83 | 1.59282 / 68.6 | element 6 |
| 11 | -23.12 | 1.5 | air |  |
| 12 | infinity | 2.18 | air | stop |
| 13 | 22.78 | 4.7 | 1.53775 / 74.7 | element 7 |
| 14 | -9.334 | 1 | 1.80518 / 25.4 | element 8 |
| 15 | -17.675 | 0.57 | air |  |
| 16 | -9.5 | 2.9 | 1.834 / 37.2 | element 9 |
| 17 | -9.226 | d17 | air | asphere |
| 18 | 14.158 | 1 | 1.85135 / 40.1 | element 10, asphere |
| 19 | 7.73 | d19 | air | asphere |
| 20 | 33.857 | 2.83 | 1.58144 / 40.8 | element 11 |
| 21 | -603.167 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.2191E-05 | -4.30589E-08 | 3.99751E-10 | -1.18058E-11 |
| 17 | 0 | 1.10442E-04 | -7.36507E-07 | 2.7019E-08 | -1.59983E-10 |
| 18 | 0 | -9.4511E-04 | 2.24365E-05 | -3.76588E-07 | 3.00125E-09 |
| 19 | 0 | -1.31918E-03 | 2.72203E-05 | -5.61796E-07 | 4.26501E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.58 | mm | 0.0743 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.85 | mm | 0.0754 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.28 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 28.13 | mm | 0.113 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.06 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.57 deg, position 2 | 10 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 53.38 | mm | 0.214 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.51 | mm | 0.166 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.61 deg, position 3 | 10 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 9.66806): the printed height is that without distortion.
