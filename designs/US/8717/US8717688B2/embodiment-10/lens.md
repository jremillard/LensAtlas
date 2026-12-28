# Miniature camera lens, 5 elements, 3.23 mm, f/2.5

- lens: US8717688B2/embodiment-10
- source: US8717688B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.23
- f_number: 2.5
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.23 mm at f/2.5, with a half field
of 34.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.242 | 0.465 | 1.544 / 55.9 | element 1, asphere |
| 2 | 8.224 | 0.03 | air | asphere |
| 3 | infinity | 0.146 | air | stop |
| 4 | -2.607 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 28.472 | 0.193 | air | asphere |
| 6 | 1.594 | 0.383 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.834 | 0.28 | air | asphere |
| 8 | -1.815 | 0.458 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.06 | 0.255 | air | asphere |
| 10 | 2.752 | 0.776 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.325 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.156 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.6404 | 6.1185E-02 | 3.3692E-01 | -1.5793E+00 | 3.5503E+00 | -4.0862E+00 | 1.3279E+00 |
| 2 | -1 | -9.6201E-02 | 5.75E-02 | -1.1216E-01 | -1.2165E+00 | 2.1859E+00 | -1.1136E+00 |
| 4 | -0.54737 | 7.6749E-03 | 6.5308E-01 | -1.4758E+00 | 1.0215E+00 | 7.2879E-01 | -7.665E-01 |
| 5 | -27.564 | -1.2412E-01 | 1.1582E+00 | -1.8586E+00 | 8.9098E-01 | 1.7509E+00 | -1.2268E+00 |
| 6 | -8.0375 | -1.7291E-01 | 4.3501E-01 | -1.8865E+00 | 4.5985E+00 | -7.1322E+00 | 4.192E+00 |
| 7 | 1 | -1.1241E-01 | -4.4549E-01 | 1.0626E+00 | -1.6281E+00 | 1.1385E+00 | -2.4882E-01 |
| 8 | -0.61249 | -3.3807E-02 | -4.4535E-01 | 5.1335E-01 | 9.6866E-01 | -1.4748E+00 | 5.119E-01 |
| 9 | -0.82024 | -3.8823E-01 | 5.8986E-01 | -9.583E-01 | 1.381E+00 | -9.082E-01 | 2.0261E-01 |
| 10 | -43.61 | -4.5796E-01 | 1.7899E-01 | 7.8678E-02 | -1.1402E-01 | 1.9956E-02 | -1.7193E-03 |
| 11 | -4.8186 | -2.2019E-01 | 1.6443E-01 | -9.1522E-02 | 3.1905E-02 | -6.6599E-03 | 6.1067E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.23 | mm | 0.0129 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.72 | mm | 0.0298 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.2 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -82.54 | mm | 0.66 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.9 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
