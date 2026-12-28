# Wide-angle lens, 6 elements, 1.8 mm, f/2.18

- lens: US10025072B2/embodiment-9
- source: US10025072B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 2.18
- half_field_deg: 57.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.8 mm at f/2.18, with a half field of 57.4 degrees.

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
- Half field: 57.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.038 | air | stop |
| 2 | 13.538 | 0.303 | 1.57 / 58 | element 1, asphere |
| 3 | -12.401 | 0.078 | air | asphere |
| 4 | 6.427 | 0.271 | 1.57 / 58 | element 2, asphere |
| 5 | -8.719 | -0.123 | air | asphere |
| 6 | infinity | 0.168 | air |  |
| 7 | 1.967 | 0.21 | 1.614 / 25.9 | element 3, asphere |
| 8 | 3.131 | 0.146 | air | asphere |
| 9 | -1.127 | 0.646 | 1.57 / 58 | element 4, asphere |
| 10 | -0.87 | 0.03 | air | asphere |
| 11 | 84.612 | 0.3 | 1.68 / 18 | element 5, asphere |
| 12 | 1.362 | 0.062 | air | asphere |
| 13 | 0.481 | 0.35 | 1.57 / 58 | element 6, asphere |
| 14 | 0.648 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.195 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -48.657 | -3.0387E-01 | -6.048E-01 | 1.6863E+00 | -1.8037E+01 | 0 | 0 | 0 |
| 3 | -89.337 | -7.629E-01 | -1.5796E+00 | -4.9293E+00 | 7.3418E+00 | 0 | 0 | 0 |
| 4 | -33.459 | -3.9579E-01 | 2.5539E+00 | -4.1593E+01 | 1.3839E+02 | -2.5752E+02 | 0 | 0 |
| 5 | -34.59 | -1.0077E+00 | 5.2564E+00 | -1.7171E+01 | 1.6996E+01 | -5.609E+00 | 0 | 0 |
| 7 | -45.202 | -9.0826E-01 | -4.3957E-01 | -7.0946E+00 | 3.1252E+01 | -3.7246E+01 | 1.3382E+01 | 0 |
| 8 | -25.537 | -1.8697E-01 | -1.965E+00 | 5.4713E+00 | -6.2326E+00 | 3.0537E+00 | -5.3372E-01 | 0 |
| 9 | -21.365 | -1.9222E+00 | 9.3428E+00 | -1.9922E+01 | 2.3709E+01 | -1.6E+01 | 5.563E+00 | -7.5969E-01 |
| 10 | -1.3405 | -7.9082E-01 | 2.3539E+00 | -5.5098E+00 | 8.378E+00 | -6.5968E+00 | 2.495E+00 | -3.6176E-01 |
| 11 | -1 | 7.2107E-01 | -1.6303E+00 | 1.6298E+00 | -9.3901E-01 | 3.0026E-01 | -5.2094E-02 | 4.0869E-03 |
| 12 | -19.952 | 6.7915E-01 | -1.44E+00 | 1.3308E+00 | -6.8066E-01 | 1.9596E-01 | -2.9542E-02 | 1.8E-03 |
| 13 | -2.3033 | -5.5741E-01 | 7.3272E-01 | -6.1364E-01 | 2.7391E-01 | -6.4231E-02 | 7.4921E-03 | -3.4263E-04 |
| 14 | -1.5282 | -8.1078E-01 | 8.108E-01 | -4.2254E-01 | 1.0998E-01 | -1.2515E-02 | 2.0402E-04 | 4.1241E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.4 | mm | 0.0912 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.53 | mm | 0.0522 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.06 | mm | 0.0645 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.86 | mm | 0.0149 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
