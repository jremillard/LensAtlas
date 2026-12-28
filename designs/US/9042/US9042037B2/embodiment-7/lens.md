# Miniature camera lens, 4 elements, 2.44 mm, f/2.5

- lens: US9042037B2/embodiment-7
- source: US9042037B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.44
- f_number: 2.5
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.44 mm at f/2.5, with a half field
of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.025 | air | stop |
| 2 | 1.302 | 0.511 | 1.514 / 56.8 | element 1, asphere |
| 3 | -42.582 | 0.182 | air | asphere |
| 4 | 28.501 | 0.337 | 1.65 / 21.4 | element 2, asphere |
| 5 | 46.331 | 0.11 | air | asphere |
| 6 | -0.98 | 0.417 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.731 | 0.267 | air | asphere |
| 8 | 2.238 | 0.427 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.744 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.8708 | 6.9074E-02 | -1.7368E-01 | -1.0236E+00 | 2.1488E+00 | -1.8372E+00 | -2.3113E+01 | 2.1824E+01 |
| 3 | -42.497 | -5.2482E-01 | -5.454E-01 | -1.4903E-01 | 7.0246E-02 | 1.3268E+00 | 2.1984E+00 | -1.1351E+01 |
| 4 | 99 | -6.0627E-01 | -1.5947E+00 | -1.6581E-01 | 9.3486E+00 | -5.2256E+00 | 5.4668E-02 | -6.4694E+00 |
| 5 | 88.429 | 6.328E-01 | -2.362E+00 | 2.3883E+00 | -2.936E-01 | -2.0048E+00 | 1.206E-01 | 3.6269E+00 |
| 6 | -7.1804 | 9.793E-01 | -1.1744E+00 | -1.7457E+00 | 3.7606E+00 | -1.6517E+00 | 2.7611E-01 | 6.8379E-01 |
| 7 | -3.3189 | -3.8452E-02 | -3.2346E-01 | 5.1661E-01 | 1.4152E-01 | 4.7071E-01 | 1.6668E-01 | -5.2467E-01 |
| 8 | -17.188 | -3.9767E-01 | -6.6065E-01 | 1.2616E+00 | -1.1099E+00 | 2.5793E-01 | 1.4934E-01 | -1.2742E-01 |
| 9 | -4.3482 | -3.1026E-01 | 1.4933E-01 | -2.4221E-03 | -7.2878E-02 | 4.5754E-02 | -1.088E-02 | 6.3705E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.44 | mm | 0.00976 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.47 | mm | 0.0198 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 113.15 | mm | 0.905 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.28 | mm | 0.0182 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
