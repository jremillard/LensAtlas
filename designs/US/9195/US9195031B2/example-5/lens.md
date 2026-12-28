# Miniature camera lens, 5 elements, 3.81 mm, f/2.25

- lens: US9195031B2/example-5
- source: US9195031B2
- example: Example 5, TABLE-US-00005 in text.md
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
| 2 | 1.418 | 0.572 | 1.544 / 55.57 | element 1, asphere |
| 3 | -45.862 | 0.064 | air | asphere |
| 4 | 99 | 0.23 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.74 | 0.442 | air | asphere |
| 6 | 15.65 | 0.252 | 1.635 / 23.97 | element 3, asphere |
| 7 | 10.159 | 0.266 | air | asphere |
| 8 | -2.611 | 0.664 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.888 | 0.347 | air | asphere |
| 10 | -8.976 | 0.291 | 1.544 / 55.57 | element 5, asphere |
| 11 | 1.331 | 0.26 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.695 | 2.404E-01 | -1.913E-01 | 1.639E-01 | -7.624E-02 | -6.214E-02 | 0 |
| 3 | 0 | 7.778E-03 | 8.253E-03 | -2.85E-01 | 3.857E-01 | -3.106E-01 | 1.027E-01 |
| 4 | 0 | 4.809E-02 | -3.102E-02 | 1.149E-01 | -5.601E-01 | 8.083E-01 | -3.082E-01 |
| 5 | 6.149 | 7.564E-03 | 8.44E-02 | -2.866E-02 | -2.116E-01 | 3.133E-01 | -3.644E-02 |
| 6 | 0 | -2.12E-01 | -1.199E-01 | 3.009E-01 | -2.155E-01 | 0 | 0 |
| 7 | 46.18 | -1.886E-01 | -4.828E-02 | 1.149E-01 | -4.127E-02 | 1.093E-02 | 0 |
| 8 | 1.462 | -9.911E-03 | 8.133E-02 | -1.575E-01 | 1.969E-01 | -9.893E-02 | 1.693E-02 |
| 9 | -3.378 | -1.238E-01 | 1.459E-01 | -8.49E-02 | 4.023E-02 | -1.075E-02 | 8.891E-04 |
| 10 | 0 | -2.951E-03 | -2.167E-02 | 8.604E-03 | -6.228E-04 | -1.23E-04 | 1.53E-05 |
| 11 | -10.08 | -6.203E-02 | 1.586E-02 | -4.856E-03 | 9.927E-04 | -1.24E-04 | 7.588E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.25 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.3 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
