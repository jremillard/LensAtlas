# Miniature camera lens, 5 elements, 3.16 mm, f/2.4

- lens: US8717688B2/embodiment-9
- source: US8717688B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 2.4
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.16 mm at f/2.4, with a half field
of 35.2 degrees.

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
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.263 | 0.472 | 1.544 / 55.9 | element 1, asphere |
| 2 | 9.03 | 0.03 | air | asphere |
| 3 | infinity | 0.145 | air | stop |
| 4 | -3.056 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 9.677 | 0.181 | air | asphere |
| 6 | 1.677 | 0.382 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.193 | 0.261 | air | asphere |
| 8 | -1.832 | 0.516 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.565 | 0.269 | air | asphere |
| 10 | 2.705 | 0.663 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.141 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.204 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.6249 | 6.189E-02 | 3.3571E-01 | -1.5615E+00 | 3.6061E+00 | -4.0862E+00 | 1.3279E+00 |
| 2 | -1 | -7.3496E-02 | 8.5074E-02 | -9.1098E-02 | -1.3237E+00 | 2.1859E+00 | -1.1136E+00 |
| 4 | -2.7199 | 1.9066E-03 | 6.5294E-01 | -1.6689E+00 | 1.1347E+00 | 7.2879E-01 | -7.665E-01 |
| 5 | -50 | -1.1015E-01 | 1.097E+00 | -1.8651E+00 | 7.9577E-01 | 1.7509E+00 | -1.2268E+00 |
| 6 | -8.7578 | -1.8442E-01 | 4.4257E-01 | -1.8647E+00 | 4.532E+00 | -7.1322E+00 | 4.192E+00 |
| 7 | 1 | -1.2019E-01 | -4.4022E-01 | 1.0747E+00 | -1.6349E+00 | 1.1338E+00 | -2.5054E-01 |
| 8 | -0.64526 | -3.3965E-02 | -4.4018E-01 | 5.1083E-01 | 9.661E-01 | -1.476E+00 | 5.1416E-01 |
| 9 | -2.7934 | -3.8391E-01 | 5.6501E-01 | -9.561E-01 | 1.3868E+00 | -9.059E-01 | 2.0253E-01 |
| 10 | -44.6 | -4.7949E-01 | 2.2858E-01 | 6.3241E-02 | -1.1795E-01 | 2.3728E-02 | 7.9777E-04 |
| 11 | -5.2449 | -2.2209E-01 | 1.6572E-01 | -9.1342E-02 | 3.1776E-02 | -6.6836E-03 | 6.192E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.38 | mm | 0.035 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.75 | mm | 0.094 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.33 | mm | 0.0346 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
