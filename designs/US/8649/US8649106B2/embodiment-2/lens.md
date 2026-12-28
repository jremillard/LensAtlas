# Zoom lens, 10 elements, 5.14 to 58.22 mm, f/2.66 to 5.6

- lens: US8649106B2/embodiment-2
- source: US8649106B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.14 to 58.22
- f_number: 2.66 to 5.6
- half_field_deg: 40.08 to 3.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the zoom lens". It has 10 elements and 2 aspheric surfaces. The focal length is 5.14 to 58.22
mm at f/2.66 to 5.6, with a half field of 40.08 to 3.81 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.66 | 40.08 | 0.8 | 29.84 | 2.84 | 2.79 | 5.19 |
| 2 | 28.8 | 4.34 | 7.65 | 18.17 | 2.81 | 5.26 | 4.71 | 15.6 |
| 3 | 43.81 | 4.89 | 5.05 | 25.32 | 1.47 | 6.82 | 12.38 | 11.19 |
| 4 | 58.22 | 5.6 | 3.81 | 28.49 | 1.23 | 7.4 | 18.94 | 5.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.218 | 3.11 | 1.7725 / 49.6 | element 1 |
| 2 | -65.629 | 1 | 1.84666 / 23.8 | element 2 |
| 3 | -2530.897 | d3 | air |  |
| 4 | -2443.275 | 0.9 | 1.883 / 40.8 | element 3 |
| 5 | 8.57 | 4.13 | air |  |
| 6 | -18.253 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 133.25 | 0.4 | air |  |
| 8 | 27.389 | 1.79 | 1.92286 / 18.9 | element 5 |
| 9 | -97.612 | d9 | air |  |
| 10 | infinity | 1.1 | air | stop |
| 11 | 8.32 | 2.67 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -40.347 | 1.81 | air | asphere |
| 13 | 27.061 | 0.7 | 1.80518 / 25.4 | element 7 |
| 14 | 7.543 | 0.52 | air |  |
| 15 | 11.113 | 2.65 | 1.48749 / 70.2 | element 8 |
| 16 | -14.108 | d16 | air |  |
| 17 | -44.894 | 0.7 | 1.48749 / 70.2 | element 9 |
| 18 | 10.778 | d18 | air |  |
| 19 | 13.817 | 2.05 | 1.48749 / 70.2 | element 10 |
| 20 | -401.06 | d20 | air |  |
| 21 | infinity | 0.8 | 1.49831 / 65.1 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.377863 | -6.45163E-05 | 2.0453E-07 | -1.44231E-08 | 2.62605E-10 |
| 12 | 0.590971 | 1.74131E-04 | -9.43102E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.72 | mm | 0.0269 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.08 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 28.8 | mm | 0.115 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.14 | mm | 0.0686 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 43.81 | mm | 0.175 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.73 | mm | 0.0509 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 58.22 | mm | 0.233 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 7.05 | mm | 0.0291 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
