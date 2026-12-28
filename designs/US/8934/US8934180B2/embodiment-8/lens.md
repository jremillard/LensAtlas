# Miniature camera lens, 5 elements, 1.96 mm, f/2

- lens: US8934180B2/embodiment-8
- source: US8934180B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.96
- f_number: 2
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.96 mm at f/2, with a half field of
41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.065 | air | stop |
| 2 | 1.28 | 0.391 | 1.544 / 55.9 | element 1, asphere |
| 3 | 109.234 | 0.159 | air | asphere |
| 4 | -3.668 | 0.361 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.328 | 0.113 | air | asphere |
| 6 | -0.73 | 0.275 | 1.65 / 21.4 | element 3, asphere |
| 7 | -1.73 | 0.03 | air | asphere |
| 8 | -1.628 | 0.258 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.159 | 0.031 | air | asphere |
| 10 | 0.74 | 0.512 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.654 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.186 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.2225 | 2.1229E-01 | -1.0049E+00 | 3.822E+00 | -1.1053E+01 | 1.1219E+00 | -5.0358E+00 | 0 |
| 3 | -50 | -3.0267E-01 | -1.3758E+00 | 2.0741E+00 | -4.4681E+00 | -9.823E+00 | 1.0333E+01 | 0 |
| 4 | -3.4871 | -5.5526E-01 | -2.7841E-02 | -1.1983E+01 | 5.0684E+01 | -1.1589E+02 | 1.086E+02 | 0 |
| 5 | -23.403 | -1.3468E+00 | 4.1771E-01 | -5.1512E-01 | 4.4218E+00 | -4.7699E-01 | -8.3713E+00 | 0 |
| 6 | -1.4485 | -1.3041E+00 | 2.5468E+00 | -1.7437E+00 | 9.5904E+00 | -2.3958E+01 | 1.739E+01 | 0 |
| 7 | -1.9992 | -8.8793E-01 | 1.5081E+00 | -3.4818E-01 | -7.2301E-01 | 7.8797E-01 | 2.2959E-01 | 0 |
| 8 | -50 | 1.5418E+00 | -5.6594E+00 | 1.2899E+01 | -2.0484E+01 | 1.8392E+01 | -6.8817E+00 | 0 |
| 9 | -1.2775 | 1.6123E+00 | -2.2215E+00 | 8.8692E-01 | 6.0771E-01 | -7.4506E-01 | 2.832E-01 | -5.5024E-02 |
| 10 | -1.9501 | -9.2205E-01 | 1.4519E+00 | -1.5479E+00 | 1.0319E+00 | -4.0192E-01 | 8.2972E-02 | -7.6822E-03 |
| 11 | -3.3724 | -3.4427E-01 | 4.3174E-01 | -3.9114E-01 | 2.1712E-01 | -7.0872E-02 | 1.2306E-02 | -8.8804E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.96 | mm | 0.00784 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.38 | mm | 0.019 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.18 | mm | 0.0174 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.41 | mm | 0.0753 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
