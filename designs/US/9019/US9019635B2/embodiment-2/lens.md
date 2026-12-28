# Miniature camera lens, 6 elements, 4.42 mm, f/2.2

- lens: US9019635B2/embodiment-2
- source: US9019635B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.42
- f_number: 2.2
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens assembly
and optical imaging device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.42 mm
at f/2.2, with a half field of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.296 | air | stop |
| 2 | 1.828 | 0.682 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.042 | 0.114 | air | asphere |
| 4 | 9.432 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.458 | 0.479 | air | asphere |
| 6 | 14.623 | 0.408 | 1.544 / 55.9 | element 3, asphere |
| 7 | -19.29 | 0.33 | air | asphere |
| 8 | -1.441 | 0.27 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.741 | 0.118 | air | asphere |
| 10 | -100 | 0.729 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.807 | 0.69 | air | asphere |
| 12 | -2.951 | 0.4 | 1.535 / 55.7 | element 6, asphere |
| 13 | 3.178 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.20952 | -1.974E-04 | -4.4258E-03 | 1.0538E-02 | -1.843E-02 | 1.5083E-02 | -6.2791E-03 |
| 3 | -1 | -5.2544E-02 | 5.3292E-02 | -1.2911E-02 | -3.843E-02 | 3.3893E-02 | -1.1957E-02 |
| 4 | -29.364 | -1.0477E-01 | 1.641E-01 | -9.2031E-02 | -1.4619E-04 | 2.0764E-02 | -7.0347E-03 |
| 5 | -14.072 | -2.4055E-02 | 1.1529E-01 | -6.0798E-02 | 1.2681E-02 | 5.5946E-03 | 8.0573E-04 |
| 6 | -1 | -9.933E-02 | -2.1195E-02 | -9.3678E-03 | 1.2324E-02 | -1.1956E-02 | 6.6005E-03 |
| 7 | -1 | -4.4202E-02 | -4.6642E-02 | 1.4686E-02 | -8.8214E-05 | -1.9897E-03 | 9.5521E-04 |
| 8 | -0.97575 | 1.9692E-01 | -1.8048E-01 | 1.4345E-01 | -7.7632E-02 | 2.3447E-02 | -3.113E-03 |
| 9 | -0.89313 | 1.1867E-01 | -7.2024E-02 | 4.346E-02 | -2.0276E-02 | 4.9303E-03 | -4.2118E-04 |
| 10 | -1 | -6.2168E-02 | 4.4489E-02 | -1.8013E-02 | 3.1804E-03 | -1.0013E-04 | -1.7816E-05 |
| 11 | -2.8777 | -2.39E-02 | 6.5326E-03 | 9.2776E-03 | -4.4931E-03 | 7.6136E-04 | -4.6005E-05 |
| 12 | -13.972 | -3.1933E-02 | 8.5086E-03 | -9.2289E-04 | 1.5571E-05 | 5.8806E-06 | -3.6988E-07 |
| 13 | -3.9075 | -3.575E-02 | 6.9777E-03 | -1.0414E-03 | 9.5028E-05 | -6.2342E-06 | 2.1886E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.42 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.92 | mm | 0.0314 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.53 | mm | 0.0682 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.35 | mm | 0.123 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.97 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
