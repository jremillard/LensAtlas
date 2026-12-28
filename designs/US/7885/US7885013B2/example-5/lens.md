# Zoom lens, 9 elements, 5.12 to 48.96 mm, f/3.3 to 6.01

- lens: US7885013B2/example-5
- source: US7885013B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.12 to 48.96
- f_number: 3.3 to 6.01
- half_field_deg: 40.26 to 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.12 to 48.96 mm at f/3.3
to 6.01, with a half field of 40.26 to 4.51 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.3 | 40.26 | 0.22 | 15.5 | 3.49 | 3.94 |
| 2 | 8.76 | 4.23 | 23.7 | 3.62 | 11.82 | 8.39 | 3.4 |
| 3 | 15.93 | 5 | 13.365 | 8.54 | 8.18 | 12.35 | 3.71 |
| 4 | 28.29 | 5.62 | 7.675 | 13.19 | 5.41 | 15.18 | 3.4 |
| 5 | 48.96 | 6.01 | 4.51 | 16.42 | 1.39 | 16.8 | 3.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.484 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 19.039 | 3.57 | 1.76802 / 49.24 | element 2 |
| 3 | -142.037 | d3 | air | asphere |
| 4 | -83.779 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 7.043 | 2.45 | air | asphere |
| 6 | -209.901 | 1.82 | 1.94595 / 17.98 | element 4 |
| 7 | -14.409 | 0.7 | 1.76802 / 49.24 | element 5 |
| 8 | 59.068 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.492 | 2.38 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -18.302 | 0.1 | air | asphere |
| 12 | 5.217 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 34.074 | 0.51 | 2.0033 / 28.27 | element 8 |
| 14 | 3.421 | d14 | air |  |
| 15 | 25.754 | 2.63 | 1.76802 / 49.24 | element 9, asphere |
| 16 | -16.836 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.85007E-06 | 6.48772E-10 | -1.78686E-10 | 9.92964E-13 |
| 4 | 9.661 | 3.86707E-05 | -9.71266E-07 | 4.00322E-08 | -4.59818E-10 |
| 5 | 0.487 | 3.15015E-05 | 6.2189E-06 | -5.15861E-07 | 1.52931E-08 |
| 8 | -1.686 | -3.65583E-04 | -2.14376E-06 | 9.39262E-08 | -8.53029E-09 |
| 10 | 1.266 | -1.65072E-03 | -5.88005E-05 | -5.46088E-06 | -2.59951E-07 |
| 11 | -6.076 | 1.19118E-04 | 4.57799E-06 | -7.41918E-06 | 5.32189E-07 |
| 15 | 0 | 7.57492E-05 | -5.18922E-07 | 0 | 0 |
| 16 | 0 | 1.02405E-04 | -1.89883E-06 | 2.69622E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.26 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.76 | mm | 0.035 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.85 | mm | 0.0194 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.7 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 15.93 | mm | 0.0637 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.16 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.365 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 28.29 | mm | 0.113 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.86 | mm | 0.0194 | printed | TABLE-US-00005 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.675 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 48.96 | mm | 0.196 | printed | TABLE-US-00005 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.82 | mm | 0.0245 | printed | TABLE-US-00005 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.51 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
