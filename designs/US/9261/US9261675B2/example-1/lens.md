# Miniature camera lens, 5 elements, 3.782 mm, f/2.26

- lens: US9261675B2/example-1
- source: US9261675B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.782
- f_number: 2.26
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.782 mm at f/2.26, with a half field of 37.2 degrees.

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
| 2 | 1.525 | 0.532 | 1.544 / 55.57 | element 1, asphere |
| 3 | -8.571 | 0.067 | air | asphere |
| 4 | -4.932 | 0.239 | 1.639 / 23.25 | element 2, asphere |
| 5 | 5.899 | 0.307 | air | asphere |
| 6 | 6.157 | 0.261 | 1.639 / 23.25 | element 3, asphere |
| 7 | 6.731 | 0.456 | air | asphere |
| 8 | -1.621 | 0.502 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.805 | 0.343 | air | asphere |
| 10 | -11.806 | 0.377 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.378 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.1968 | -3.519E-02 | 6.053E-02 | -2.964E-01 | 4.222E-01 | -3.53E-01 | 5.217E-02 |
| 3 | 0 | -9.821E-02 | 5.79E-01 | -1.88E+00 | 3.545E+00 | -3.839E+00 | 1.659E+00 |
| 4 | 0 | -7.731E-02 | 9.148E-01 | -2.703E+00 | 4.982E+00 | -5.225E+00 | 2.233E+00 |
| 5 | -8.601 | -1.138E-01 | 4.972E-01 | -1.389E+00 | 2.368E+00 | -2.548E+00 | 1.019E+00 |
| 6 | 0 | -3.901E-01 | 1.254E-01 | -7.86E-01 | 1.428E+00 | -1.258E+00 | 4.887E-01 |
| 7 | 0 | -2.385E-01 | 5.487E-02 | -1.498E-01 | 1.81E-01 | 1.414E-02 | 1.849E-02 |
| 8 | 0 | -1.686E-02 | 1.942E-01 | -9.925E-02 | -1.31E-01 | 2.003E-01 | -7.832E-02 |
| 9 | -2.382 | -1.055E-01 | 8.526E-02 | 8.221E-03 | 1.73E-02 | -2.461E-02 | 5.025E-03 |
| 10 | 0 | -2.935E-02 | -1.856E-02 | 1.086E-02 | -2.562E-03 | 3.97E-04 | -3.176E-05 |
| 11 | -10.01 | -8.198E-02 | 2.88E-02 | -1.036E-02 | 2.194E-03 | -2.529E-04 | 9.651E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.782 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.2 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
