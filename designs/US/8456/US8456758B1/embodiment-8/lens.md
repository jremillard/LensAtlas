# Miniature camera lens, 5 elements, 3.74 mm, f/2.65

- lens: US8456758B1/embodiment-8
- source: US8456758B1
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.65
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.74 mm at f/2.65, with a half field
of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.74511 | 0.611 | 1.53 / 55.8 | element 1, asphere |
| 3 | -7.7737 | 0.114 | air | asphere |
| 4 | -3.0753 | 0.233 | 1.64 / 23.3 | element 2, asphere |
| 5 | -10.929 | 0.28 | air | asphere |
| 6 | -7.7326 | 0.241 | 1.53 / 55.8 | element 3, asphere |
| 7 | -18.856 | 0.393 | air | asphere |
| 8 | -2.96227 | 0.524 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.42134 | 0.162 | air | asphere |
| 10 | 2.6821 | 0.836 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.06605 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.36266 | 1.92062E-02 | -7.50533E-02 | 1.51423E-01 | -2.98355E-01 | 0 | 0 | 0 |
| 3 | 1 | -9.86153E-02 | -2.45255E-01 | 2.34786E-01 | -2.40437E-01 | 0 | 0 | 0 |
| 4 | -21.6601 | -1.3578E-01 | -2.84536E-02 | 2.27791E-03 | 0 | 0 | 0 | 0 |
| 5 | -90 | 9.37126E-04 | 4.29392E-02 | -3.15188E-02 | 0 | 0 | 0 | 0 |
| 6 | -1.59522 | -1.00356E-01 | 1.77829E-02 | 7.04923E-02 | 2.34781E-03 | 0 | 0 | 0 |
| 7 | 0.714848 | -2.4407E-02 | -1.90875E-02 | 2.15901E-02 | 4.50515E-02 | 0 | 0 | 0 |
| 8 | 1 | 2.0309E-01 | -1.8947E-01 | 1.13542E-01 | -5.3648E-02 | 1.13463E-02 | 0 | 0 |
| 9 | -1.70698 | 8.58505E-02 | -2.06838E-03 | 3.37376E-03 | -1.12385E-02 | 7.85393E-03 | -2.71094E-03 | 3.0558E-04 |
| 10 | -18.48 | -1.19138E-01 | 6.03943E-02 | -1.36419E-02 | 1.63544E-03 | -1.01775E-04 | 1.97813E-06 | 0 |
| 11 | -4.81347 | -6.17602E-02 | 2.31699E-02 | -5.30315E-03 | 6.66135E-04 | -3.69324E-05 | 3.58619E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.77 | mm | 0.0542 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.92 | mm | 0.199 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.07 | mm | 0.0326 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
