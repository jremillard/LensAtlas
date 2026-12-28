# Miniature camera lens, 5 elements, 3.81 mm, f/2.25

- lens: US9195031B2/example-4
- source: US9195031B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.25
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.81 mm at f/2.25, with a half field of 37.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.245 | air | stop |
| 2 | 1.405 | 0.638 | 1.544 / 55.57 | element 1, asphere |
| 3 | -24.855 | 0.034 | air | asphere |
| 4 | 99 | 0.23 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.652 | 0.458 | air | asphere |
| 6 | 27.534 | 0.242 | 1.635 / 23.97 | element 3, asphere |
| 7 | 12.646 | 0.247 | air | asphere |
| 8 | -2.571 | 0.685 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.878 | 0.345 | air | asphere |
| 10 | -7.417 | 0.285 | 1.544 / 55.57 | element 5, asphere |
| 11 | 1.338 | 0.26 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.581 | 2.44E-01 | -1.873E-01 | 1.573E-01 | -5.118E-02 | -6.348E-02 | 0 |
| 3 | 0 | 1.53E-02 | 1.616E-03 | -2.969E-01 | 3.977E-01 | -3.108E-01 | 1.011E-01 |
| 4 | 0 | 4.485E-02 | -3.43E-02 | 1.114E-01 | -5.814E-01 | 8.082E-01 | -3.08E-01 |
| 5 | 6.192 | 1.637E-04 | 8.551E-02 | -2.482E-02 | -2.139E-01 | 3.053E-01 | -3.097E-02 |
| 6 | 0 | -2.14E-01 | -1.196E-01 | 2.945E-01 | -2.163E-01 | 1.234E-02 | 0 |
| 7 | 76.27 | -1.872E-01 | -5.371E-02 | 1.111E-01 | -3.996E-02 | 1.1E-02 | 0 |
| 8 | 1.349 | -1.743E-02 | 7.802E-02 | -1.591E-01 | 1.974E-01 | -9.809E-02 | 1.67E-02 |
| 9 | -3.355 | -1.312E-01 | 1.421E-01 | -8.525E-02 | 4.093E-02 | -1.057E-02 | 8.015E-04 |
| 10 | 0 | -3.799E-03 | -2.146E-02 | 8.612E-03 | -6.283E-04 | -1.237E-04 | 1.543E-05 |
| 11 | -10.54 | -6.337E-02 | 1.597E-02 | -4.89E-03 | 9.913E-04 | -1.245E-04 | 7.563E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.22 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.3 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
