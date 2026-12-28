# Miniature camera lens, 5 elements, 2.87 mm, f/2.43

- lens: US9575288B2/example-1
- source: US9575288B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.43
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.87 mm at f/2.43, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.194 | 0.407 | 1.544 / 55.57 | element 1, asphere |
| 3 | -6.81 | 0.025 | air | asphere |
| 4 | 93.011 | 0.23 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.871 | 0.245 | air | asphere |
| 6 | 6.326 | 0.299 | 1.544 / 55.57 | element 3, asphere |
| 7 | 7.112 | 0.259 | air | asphere |
| 8 | -15.208 | 0.391 | 1.544 / 55.57 | element 4, asphere |
| 9 | -1.18 | 0.293 | air | asphere |
| 10 | -25.466 | 0.307 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.083 | 0.13 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.552 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.874E-02 | -1.916E-01 | 5.894E-01 | -1.646E+00 | 0 | 0 | 0 |
| 3 | 0 | 1.756E-01 | -3.582E-01 | -9.637E-01 | 1.218E+00 | 0 | 0 | 0 |
| 4 | 0 | 1.767E-01 | 2.466E-01 | -2.274E+00 | 3.332E+00 | 0 | 0 | 0 |
| 5 | 5.002 | -7.087E-02 | 3.872E-01 | -7.482E-01 | 3.652E-01 | 0 | 0 | 0 |
| 6 | 0 | -3.749E-01 | 2.033E-01 | 3.965E-01 | 0 | 0 | 0 | 0 |
| 7 | 0 | -4.213E-01 | 1.708E-01 | -4.162E-01 | 8.669E-01 | -5.005E-02 | 0 | 0 |
| 8 | 0 | 9.612E-02 | -2.777E-01 | -3.864E-02 | 0 | 0 | 0 | 0 |
| 9 | -7.504 | 3.88E-03 | 3.753E-01 | -6.196E-01 | 3.683E-01 | -8.31E-02 | 0 | 0 |
| 10 | 26.44 | -3.392E-01 | 2.261E-01 | -6.696E-02 | 8.6E-03 | 0 | 0 | 0 |
| 11 | -7.8 | -2.245E-01 | 1.474E-01 | -7.869E-02 | 2.247E-02 | -3.352E-03 | 1.549E-04 | 2.749E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.82 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
