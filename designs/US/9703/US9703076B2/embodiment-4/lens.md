# Wide-angle lens, 5 elements, 3.091 mm, f/1.8

- lens: US9703076B2/embodiment-4
- source: US9703076B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.091
- f_number: 1.8
- half_field_deg: 69.99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 6 aspheric surfaces. The focal length is 3.091 mm at f/1.8,
with a half field of 69.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.9946 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -364.725 | 1.020897 | 1.63853 / 55.45 | element 1 |
| 2 | 4.78823 | 4.889798 | air |  |
| 3 | -77.8196 | 7.102083 | 1.607 / 26.6 | element 2, asphere |
| 4 | -10.3333 | 0.688345 | air | asphere |
| 5 | infinity | 0.056885 | air | stop |
| 6 | 4.15623 | 1.575291 | 1.63853 / 55.45 | element 3 |
| 7 | -7.49948 | 0.05 | air |  |
| 8 | -7.90771 | 0.4 | 1.64 / 23.3 | element 4, asphere |
| 9 | 3.98254 | 0.05 | air | asphere |
| 10 | 2.92345 | 3.101981 | 1.565 / 58 | element 5, asphere |
| 11 | 6.40349 | 1 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 1.704596 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 18.498754 | -1.96367E-03 | -3.61242E-05 | -2.04164E-06 | -7.23936E-08 | 2.86388E-08 | -1.23971E-09 |
| 4 | 6.511311 | -1.42495E-03 | 1.59842E-04 | 1.22506E-05 | -1.28787E-06 | -8.37518E-08 | 2.22988E-08 |
| 8 | -26.020225 | -3.37992E-03 | 6.15969E-04 | -1.80095E-04 | 2.80931E-05 | -1.95739E-06 | 3.66678E-08 |
| 9 | -0.37377 | 5.27692E-03 | -5.01365E-04 | -3.80769E-05 | 1.65263E-05 | 9.88359E-07 | -7.12683E-08 |
| 10 | -1.11078 | -7.16793E-04 | 2.41849E-04 | -1.69049E-04 | 3.02435E-05 | -1.45392E-06 | 4.52956E-08 |
| 11 | -10.030622 | 1.18712E-02 | -1.21724E-03 | 3.9891E-04 | -8.86795E-05 | 8.81357E-06 | -2.72825E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.09066 | mm | 0.0124 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.36928 | mm | 0.059 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 18.7497 | mm | 0.15 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.40678 | mm | 0.0353 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.05336 | mm | 0.0324 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.17685 | mm | 0.0574 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
