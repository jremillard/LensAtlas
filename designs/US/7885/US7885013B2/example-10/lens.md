# Zoom lens, 9 elements, 5.09 to 49.11 mm, f/3.24 to 6.02

- lens: US7885013B2/example-10
- source: US7885013B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.09 to 49.11
- f_number: 3.24 to 6.02
- half_field_deg: 40.56 to 4.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.09 to 49.11 mm at
f/3.24 to 6.02, with a half field of 40.56 to 4.44 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 3.24 | 40.56 | 0.3 | 15.75 | 2.98 | 4.59 |
| 2 | 8.84 | 4.3 | 23.745 | 3.56 | 11.28 | 9.27 | 3.47 |
| 3 | 15.45 | 5.17 | 13.8 | 9.14 | 7.52 | 13.44 | 4.02 |
| 4 | 28.06 | 5.65 | 7.685 | 16.53 | 4.79 | 15.87 | 4.24 |
| 5 | 49.11 | 6.02 | 4.44 | 21.35 | 1.64 | 17.67 | 3.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.057 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 20.324 | 3.8 | 1.58913 / 61.14 | element 2 |
| 3 | -90.043 | d3 | air | asphere |
| 4 | -228.052 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.471 | 3.38 | air | asphere |
| 6 | -49.444 | 1.78 | 1.94595 / 17.98 | element 4 |
| 7 | -13.033 | 0.7 | 1.7432 / 49.34 | element 5 |
| 8 | -200 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 6.084 | 3.32 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -14.229 | 0.14 | air | asphere |
| 12 | 8.776 | 1.88 | 1.497 / 81.54 | element 7 |
| 13 | -6.821 | 0.39 | 1.61293 / 37 | element 8 |
| 14 | 4.07 | d14 | air |  |
| 15 | 22.34 | 2.72 | 1.52542 / 55.78 | element 9, asphere |
| 16 | -16.652 | 0 | air | asphere |
| 17 | infinity | d17 | air |  |
| 18 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.76723E-06 | -5.17775E-09 | -3.05628E-11 | 3.05364E-13 | -1.22198E-15 |
| 4 | 0 | 5.918E-05 | -2.71411E-06 | 2.98672E-08 | -2.27323E-10 | 0 |
| 5 | 0 | 2.01E-04 | 7.54437E-06 | -3.08734E-07 | 1.5641E-08 | -8.56105E-10 |
| 8 | 0 | -2.82631E-04 | -6.23538E-06 | 4.00871E-07 | -1.47767E-08 | 2.95296E-10 |
| 10 | 0 | -4.86039E-04 | -8.24264E-06 | 6.6118E-07 | -7.89566E-08 | 2.77593E-09 |
| 11 | 0 | 3.02859E-04 | -7.10097E-06 | 1.24832E-06 | -1.31994E-07 | 5.25802E-09 |
| 15 | 0 | 5.85E-05 | -1.20206E-06 | -7.7418E-28 | 0 | 0 |
| 16 | 0 | 2.70961E-05 | -2.27806E-06 | 3.88946E-28 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.12 | mm | 0.0245 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.56 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 8.84 | mm | 0.0354 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.96 | mm | 0.0198 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 15.45 | mm | 0.0618 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.51 | mm | 0.022 | printed | TABLE-US-00010 or the text next to it |
| f_4 | focal length | position 4 | 28.06 | mm | 0.112 | printed | TABLE-US-00010 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.74 | mm | 0.023 | printed | TABLE-US-00010 or the text next to it |
| f_5 | focal length | position 5 | 49.11 | mm | 0.196 | printed | TABLE-US-00010 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 5.43 | mm | 0.0246 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
