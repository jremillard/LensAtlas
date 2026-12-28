# Miniature camera lens, 6 elements, 3.95 mm, f/2.24

- lens: US9977222B2/embodiment-5
- source: US9977222B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.24
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.95 mm at f/2.24, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.306 | air | stop |
| 2 | 1.397 | 0.49 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.114 | 0.111 | air | asphere |
| 4 | 4.592 | 0.225 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.116 | 0.17 | air | asphere |
| 6 | infinity | 0.026 | air |  |
| 7 | 4.519 | 0.418 | 1.544 / 55.9 | element 3, asphere |
| 8 | -13.924 | 0.208 | air | asphere |
| 9 | -1.925 | 0.31 | 1.639 / 23.5 | element 4, asphere |
| 10 | -2.263 | 0.253 | air | asphere |
| 11 | 3.443 | 0.399 | 1.544 / 55.9 | element 5, asphere |
| 12 | 3.185 | 0.325 | air | asphere |
| 13 | 2.782 | 0.55 | 1.544 / 55.9 | element 6, asphere |
| 14 | 1.575 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.24898 | 1.377E-02 | -2.9989E-02 | 2.3487E-01 | -6.6339E-01 | 8.7875E-01 | -4.6378E-01 | 0 |
| 3 | -3.6044 | -1.9421E-01 | 4.58E-01 | -1.0266E+00 | 1.825E+00 | -1.9049E+00 | 7.2781E-01 | 0 |
| 4 | -52.73 | -3.6797E-01 | 1.0026E+00 | -1.7916E+00 | 2.7753E+00 | -2.8936E+00 | 1.2481E+00 | 0 |
| 5 | -32.485 | 5.7987E-02 | -1.3364E-01 | 9.3016E-01 | -1.4006E+00 | 9.4498E-01 | -1.84E-01 | 0 |
| 7 | -0.033159 | -1.2067E-01 | -1.482E-01 | 7.0117E-01 | -1.5463E+00 | 1.7837E+00 | -7.0981E-01 | 0 |
| 8 | 53.448 | -4.5723E-02 | 1.1295E-01 | -5.2418E-01 | 4.7689E-01 | 2.5783E-01 | -5.6009E-01 | 2.3892E-01 |
| 9 | -2.3409 | 2.8199E-02 | 2.2055E-01 | -6.9374E-01 | 8.7807E-01 | -4.3814E-01 | 4.896E-02 | 0 |
| 10 | -9.2901 | -9.5121E-02 | 2.168E-01 | -4.1628E-01 | 5.5284E-01 | -3.5377E-01 | 9.6761E-02 | -8.2319E-03 |
| 11 | -4.6563 | -6.3834E-02 | -7.5201E-02 | -1.8643E-02 | 7.0085E-02 | -4.8807E-02 | 7.297E-03 | 1.297E-03 |
| 12 | -26.137 | 4.3787E-02 | -1.7331E-01 | 1.231E-01 | -4.6184E-02 | 5.7871E-03 | 1.0976E-03 | -2.5978E-04 |
| 13 | -1.5397 | -2.7963E-01 | 7.1739E-02 | 5.2214E-03 | -5.3665E-03 | 9.8204E-04 | -7.5446E-05 | 2.0456E-06 |
| 14 | -1.0476 | -2.7773E-01 | 1.3261E-01 | -5.2838E-02 | 1.5225E-02 | -2.7471E-03 | 2.6802E-04 | -1.0624E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.37 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.32 | mm | 0.0506 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -31.46 | mm | 0.252 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -172.53 | mm | 1.38 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.95 | mm | 0.0636 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
