# Wide-angle lens, 7 elements, 2.42 mm, f/2.3

- lens: US9952413B2/example-4
- source: US9952413B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.42
- f_number: 2.3
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 8 aspheric surfaces. The focal length is 2.42 mm at f/2.3, with a half field of
56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.3083 | 1.5 | 1.72916 / 54.67 | element 1 |
| 2 | 7.5879 | 2.5 | air |  |
| 3 | 5.4101 | 1.0429 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 1.7596 | 2.5 | air | asphere |
| 5 | 7.5182 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | -240.5982 | 2 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | -6.3769 | 1 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 76.2318 | 0.2 | air | asphere |
| 10 | 8.003 | 2 | 1.59522 / 67.73 | element 5 |
| 11 | -4.6752 | 0.2 | air |  |
| 12 | 6.6741 | 2.5 | 1.53112 / 55.3 | element 6, asphere |
| 13 | -3.1301 | 0.2 | air | asphere |
| 14 | -3.3771 | 0.9 | 1.6336 / 23.61 | element 7, asphere |
| 15 | -10.7684 | 3.0704 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.8241269 | -1.0044432E-03 | -2.6668562E-04 | -2.4704942E-05 | 4.7137355E-06 | 1.2433618E-06 | 8.9977975E-09 | -2.4374234E-08 |
| 4 | -1.051470598 | -8.7797957E-04 | -5.2602647E-05 | -1.1377757E-05 | -8.4757849E-06 | -1.9228245E-06 | -8.1517736E-08 | -2.5064098E-08 |
| 8 | 8.6944368 | 4.0106047E-05 | -1.2853033E-04 | -1.1181143E-04 | 1.6709921E-04 | 6.9909242E-05 | -4.5633625E-05 | 3.6913088E-05 |
| 9 | -0.69712548 | -1.8703055E-05 | 2.1969524E-04 | 1.3676257E-04 | 7.201618E-05 | 2.0364301E-05 | 3.3911345E-05 | 1.0236245E-05 |
| 12 | 0.1693812 | -2.4998187E-04 | -6.9176242E-05 | 3.5861943E-05 | 1.3856065E-05 | 2.9546402E-06 | 7.3207527E-07 | 1.5994114E-07 |
| 13 | -1.80047087 | -1.8312155E-04 | 4.9434286E-04 | 1.3444871E-04 | -1.597761E-05 | -7.6691613E-06 | -1.2141923E-07 | 2.3658218E-07 |
| 14 | -0.63934764 | 2.0239831E-03 | 2.3426808E-04 | 5.8407226E-05 | 1.4163457E-05 | 3.8963531E-06 | -5.319998E-07 | -2.4530953E-07 |
| 15 | -11.000002 | 1.8672425E-03 | 6.7574155E-04 | 9.0121767E-05 | -6.6751039E-06 | -7.9580218E-06 | 4.5129527E-06 | 1.018237E-06 |

| surface | A10 |
|---|---|
| 3 | 4.1544918E-10 |
| 4 | -4.0068956E-09 |
| 8 | 1.1850902E-04 |
| 9 | 6.9421706E-06 |
| 12 | -6.0645847E-09 |
| 13 | 3.8068046E-08 |
| 14 | -9.0460133E-08 |
| 15 | 7.4609098E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.42 | mm | 0.00968 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
