# Zoom lens, 12 elements, 4.46 to 21.1 mm, f/3.5 to 8.09

- lens: US8243183B2/example-6
- source: US8243183B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.46 to 21.1
- f_number: 3.5 to 8.09
- half_field_deg: 43.66 to 10.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 12 elements
and 6 aspheric surfaces. The focal length is 4.46 to 21.1 mm at f/3.5 to 8.09, with a half field of
43.66 to 10.47 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.46 | 3.5 | 43.665 | 1.44 | 7.87 | 8.96 | 2.7 | 2.81 |
| 2 | 10.82 | 4.69 | 18.735 | 7.75 | 1.56 | 6.18 | 6.19 | 2.1 |
| 3 | 21.1 | 8.09 | 10.475 | 8.95 | 0.36 | 0.3 | 12.07 | 2.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.42 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 7.139 | 3.46 | air |  |
| 3 | infinity | 8 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 26.501 | 3.3 | 1.6779 / 55.34 | element 2, asphere |
| 6 | -10.594 | d6 | air | asphere |
| 7 | -12.081 | 0.48 | 1.8061 / 40.92 | element 3, asphere |
| 8 | 33.072 | 0.33 | air | asphere |
| 9 | 48.022 | 1.29 | 1.92286 / 18.9 | element 4 |
| 10 | -17.094 | 0.49 | 1.883 / 40.76 | element 5 |
| 11 | 30.808 | d11 | air |  |
| 12 | 22.885 | 0.81 | 1.92286 / 18.9 | element 6 |
| 13 | 24.638 | 0.5 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 7.817 | 3.1 | 1.52542 / 55.78 | element 7, asphere |
| 16 | -16.414 | 0.1 | air | asphere |
| 17 | 24.829 | 2.9 | 1.497 / 81.54 | element 8 |
| 18 | -6.445 | 0.5 | 1.67003 / 47.23 | element 9 |
| 19 | -10.25 | 0.3 | air |  |
| 20 | 8.129 | 2 | 1.497 / 81.54 | element 10 |
| 21 | -30.192 | 0.48 | 2.00069 / 25.46 | element 11 |
| 22 | 4.366 | d22 | air |  |
| 23 | -44.791 | 1.8 | 1.71736 / 29.52 | element 12 |
| 24 | -10.005 | d24 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.78927E-05 | 1.68625E-06 | -1.54896E-08 | 0 |
| 6 | 0.319 | 1.05793E-04 | 1.78383E-06 | -4.75593E-09 | 5.90186E-11 |
| 7 | 0 | -1.26046E-04 | 6.5708E-06 | 0 | 0 |
| 8 | 0 | -3.56766E-04 | 8.24963E-06 | 0 | 0 |
| 15 | 0 | -3.51724E-04 | -5.43471E-06 | 0 | 0 |
| 16 | 0 | 4.38931E-04 | -6.11096E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.46 | mm | 0.0178 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.35 | mm | 0.0174 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.665 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 10.82 | mm | 0.0433 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.64 | mm | 0.0146 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 21.1 | mm | 0.0844 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.64 | mm | 0.0146 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 3.93144): 3.84 is the nominal sensor half diagonal with
  residual distortion corrected electronically; the traced chief ray gives about 3.93.
