# Miniature camera lens, 4 elements, 2 mm, f/2.08

- lens: US8922914B2/embodiment-5
- source: US8922914B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2.08
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2 mm at f/2.08, with a half field of
37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.041 | air | stop |
| 2 | 1.565 | 0.477 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.18 | 0.17 | air | asphere |
| 4 | -7.308 | 0.28 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.648 | 0.142 | air | asphere |
| 6 | -1.291 | 0.542 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.408 | 0.05 | air | asphere |
| 8 | -50 | 0.372 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.54 | 0.45 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.76502 | -1.1794E-01 | -7.5448E-01 | 1.9908E+00 | -9.2872E+00 | 6.3709E-01 | -4.1868E-01 | 0 |
| 3 | -9.833 | -7.2144E-01 | -2.4271E-01 | -5.6462E-01 | 2.8312E+00 | -1.8205E+00 | -7.199E+00 | 0 |
| 4 | -0.29563 | -1.009E+00 | -1.1457E+00 | -1.5911E+00 | 2.4782E+01 | -2.5373E+01 | 0 | 0 |
| 5 | -1 | -3.4592E-01 | 8.34E-01 | -2.3188E+00 | -2.8805E+00 | 9.2674E+00 | 0 | 0 |
| 6 | 0.1751 | 1.2847E-01 | 5.1117E-01 | 1.9915E+01 | -1.1262E+02 | 2.4908E+02 | -2.4838E+02 | 9.3011E+01 |
| 7 | -3.0798 | -9.6377E-01 | 2.677E+00 | -3.5915E+00 | 2.1394E+00 | 9.003E+00 | -1.4722E+01 | 5.4937E+00 |
| 8 | -1 | 2.0736E-01 | -6.9578E-01 | 8.5847E-01 | -5.8299E-01 | -4.0628E-02 | 3.5286E-01 | -1.4678E-01 |
| 9 | -7.4198 | -2.6022E-01 | 4.1459E-01 | -6.4646E-01 | 6.1971E-01 | -3.6705E-01 | 1.1884E-01 | -1.565E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.98 | mm | 0.00784 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
