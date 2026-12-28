# Miniature camera lens, 5 elements, 8.504 mm, f/1.6

- lens: US10095006B2/embodiment-2
- source: US10095006B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.504
- f_number: 1.6
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 8.504 mm at
f/1.6, with a half field of 30 degrees.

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
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.826 | air | stop |
| 2 | 4.114310798 | 0.441 | 1.514 / 56.8 | element 1, asphere |
| 3 | 3.191384953 | 0.48 | air | asphere |
| 4 | 2.847545167 | 0.769 | 1.565 / 58 | element 2, asphere |
| 5 | 6.012172103 | 1.285 | air | asphere |
| 6 | 15.45457339 | 0.963 | 1.607 / 26.6 | element 3, asphere |
| 7 | 3.741714112 | 0.343 | air | asphere |
| 8 | 19.85906647 | 3.554 | 1.565 / 58 | element 4, asphere |
| 9 | -4.019493952 | 1.977 | air | asphere |
| 10 | 3.001310069 | 1.09 | 1.661 / 20.4 | element 5, asphere |
| 11 | 2.224914789 | 1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 1.753 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2980767 | -8.330656E-03 | 1.441662E-03 | -1.149337E-04 | 4.940275E-06 |
| 3 | -0.07419406 | -2.377301E-02 | 1.906883E-03 | -1.190789E-04 | 5.619526E-07 |
| 4 | -0.1202645 | -8.615613E-03 | -4.559027E-04 | -6.032359E-05 | -5.862813E-06 |
| 5 | 2.099998 | 1.997061E-03 | -7.699118E-04 | -1.462758E-04 | 7.940893E-06 |
| 6 | -7.99861 | -2.070481E-02 | 4.517968E-04 | 1.688388E-05 | -6.520948E-06 |
| 7 | -0.07834657 | -2.000279E-02 | 1.397869E-03 | -1.074563E-04 | 2.686354E-06 |
| 8 | 11.59122 | 2.546548E-04 | -2.927964E-04 | -2.147114E-05 | 1.947516E-06 |
| 9 | -0.1739382 | -2.432716E-03 | 5.138644E-04 | -3.834529E-05 | 1.415586E-06 |
| 10 | -2.254707 | -1.172201E-02 | 7.670735E-04 | -2.657333E-05 | 2.297212E-07 |
| 11 | -2.599737 | -9.404782E-03 | 6.160649E-04 | -2.559747E-05 | 3.863056E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.504 | mm | 0.034 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -32.948 | mm | 0.264 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.773 | mm | 0.0702 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.339 | mm | 0.0667 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.234 | mm | 0.0499 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -29.413 | mm | 0.235 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 30 deg | 5 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, refractive indices, Abbe numbers, distance to the image.
