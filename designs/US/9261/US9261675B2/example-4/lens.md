# Miniature camera lens, 5 elements, 3.791 mm, f/2.24

- lens: US9261675B2/example-4
- source: US9261675B2
- example: Example 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.791
- f_number: 2.24
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.791 mm at f/2.24, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.569 | 0.505 | 1.544 / 55.57 | element 1, asphere |
| 3 | -7.068 | 0.058 | air | asphere |
| 4 | -5.386 | 0.241 | 1.639 / 23.25 | element 2, asphere |
| 5 | 4.948 | 0.323 | air | asphere |
| 6 | 3.62 | 0.25 | 1.639 / 23.25 | element 3, asphere |
| 7 | 3.659 | 0.472 | air | asphere |
| 8 | -2.046 | 0.548 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.744 | 0.212 | air | asphere |
| 10 | -6.111 | 0.378 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.162 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.951 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.0959 | -4.33E-02 | 6.462E-02 | -3.14E-01 | 4.192E-01 | -3.53E-01 | 5.217E-02 |
| 3 | 0 | -9.415E-02 | 5.67E-01 | -1.889E+00 | 3.555E+00 | -3.839E+00 | 1.659E+00 |
| 4 | 0 | -7.391E-02 | 9.156E-01 | -2.721E+00 | 5.009E+00 | -5.225E+00 | 2.233E+00 |
| 5 | -7.413 | -1.179E-01 | 5.582E-01 | -1.502E+00 | 2.479E+00 | -2.548E+00 | 1.019E+00 |
| 6 | 0 | -3.72E-01 | 1.398E-01 | -7.17E-01 | 1.349E+00 | -1.258E+00 | 4.887E-01 |
| 7 | 0 | -2.483E-01 | 5.052E-02 | -1.342E-01 | 1.358E-01 | 1.417E-02 | 1.849E-02 |
| 8 | 0 | -5.176E-02 | 1.977E-01 | -1.098E-01 | -1.428E-01 | 2.116E-01 | -7.832E-02 |
| 9 | -2.766 | -1.136E-01 | 9.118E-02 | 9.735E-03 | 1.726E-02 | -2.703E-02 | 6.288E-03 |
| 10 | 0 | -1.116E-02 | -1.806E-02 | 1.059E-02 | -2.737E-03 | 3.747E-04 | -1.996E-05 |
| 11 | -11.16 | -8.978E-02 | 3.53E-02 | -1.199E-02 | 2.201E-03 | -1.914E-04 | 1.349E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.791 | mm | 0.0152 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
