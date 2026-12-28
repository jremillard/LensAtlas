# Wide-angle lens, 6 elements, 3.21 mm, f/1.8

- lens: US9880396B2/embodiment-5
- source: US9880396B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 1.8
- half_field_deg: 89.98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 6 elements and 11 aspheric surfaces. The focal length is 3.21 mm at f/1.8,
with a half field of 89.98 degrees.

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
- Half field: 89.984 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.472 | 5.063764 | 1.565 / 58 | element 1, asphere |
| 2 | 13.85726 | 11.18694 | air | asphere |
| 3 | -30.9395 | 3.348373 | 1.565 / 58 | element 2, asphere |
| 4 | 16.78187 | 17.41978 | air | asphere |
| 5 | 115.9159 | 10 | 1.607 / 26.6 | element 3, asphere |
| 6 | -30.8739 | 27.77465 | air | conic |
| 7 | infinity | 1.860895 | air | stop |
| 8 | 17.88891 | 8.795275 | 1.543 / 56.5 | element 4, asphere |
| 9 | -7.70938 | 0.061822 | air | asphere |
| 10 | -7.67911 | 7.762908 | 1.65 / 21.4 | element 5, asphere |
| 11 | -22.9001 | 3.358363 | air | asphere |
| 12 | 9.77562 | 9.945028 | 1.565 / 58 | element 6, asphere |
| 13 | 15.80543 | 1 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.901214 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 18.087 | -1.25233E-05 | 2.60817E-08 | -1.61205E-10 | -1.66221E-12 |
| 2 | -0.075454 | 5.20998E-07 | 1.67132E-09 | -4.15487E-12 | -1.81087E-13 |
| 3 | -0.123015 | -2.98445E-06 | -3.05713E-08 | -2.75427E-10 | -2.08139E-12 |
| 4 | -0.073575 | -1.94227E-07 | 5.77196E-10 | -7.49379E-12 | -2.15792E-13 |
| 5 | -2.521768 | 5.73538E-07 | 3.16229E-09 | -1.3028E-12 | -1.02403E-13 |
| 6 | -0.132073 | 0 | 0 | 0 | 0 |
| 8 | -0.151446 | -3.37768E-06 | -3.86377E-07 | 2.24792E-08 | -7.97875E-10 |
| 9 | -0.029486 | 8.49183E-06 | 7.02672E-07 | 3.71632E-08 | 1.20833E-09 |
| 10 | -0.031902 | 1.22801E-05 | 6.5662E-07 | 2.41645E-08 | 1.47541E-09 |
| 11 | 0.467324 | -5.69254E-06 | -1.69012E-07 | 9.21197E-10 | -1.88886E-11 |
| 12 | -0.033347 | -6.68091E-06 | -9.42207E-08 | 4.18965E-09 | -1.28836E-10 |
| 13 | 4.489542 | 3.1537E-04 | 9.57986E-06 | 3.21258E-07 | 1.22436E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -27.0447 | mm | 0.216 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.7215 | mm | 0.15 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 40.9533 | mm | 0.328 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.2534 | mm | 0.09 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.0867 | mm | 0.177 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 28.3157 | mm | 0.227 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
