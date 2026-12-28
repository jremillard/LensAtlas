# Wide-angle lens, 7 elements, 2.548 mm, f/1.6

- lens: US9904014B1/embodiment-5
- source: US9904014B1
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.548
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 2.548 mm at
f/1.6, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 422.3797336 | 5.325 | 2.001 / 29.13 | element 1, asphere |
| 2 | 20.13645672 | 16.735 | air | asphere |
| 3 | -46.67535661 | 9.362 | 1.497 / 81.56 | element 2, asphere |
| 4 | 8.689511396 | 12.42 | air | asphere |
| 5 | 116.1534168 | 9.496 | 2.002 / 19.32 | element 3, asphere |
| 6 | -29.43764072 | 7.46 | air | asphere |
| 7 | infinity | 0.225 | air | stop |
| 8 | 9.828482715 | 2.521 | 1.544 / 55.96 | element 4, asphere |
| 9 | -9.905556538 | 0.2 | air | asphere |
| 10 | -21.8759728 | 0.654 | 1.661 / 20.4 | element 5, asphere |
| 11 | 5.442205584 | 0.224 | air | asphere |
| 12 | 5.60942038 | 4.264 | 1.544 / 55.96 | element 6, asphere |
| 13 | -8.340838485 | 0.382 | air | asphere |
| 14 | -8.229570064 | 0.546 | 1.661 / 20.4 | element 7, asphere |
| 15 | -19.45624788 | 6.478 | air | asphere |
| 16 | infinity | 1.55 | 1.517 / 64.2 |  |
| 17 | infinity | 0.461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 46.54639 | 6.232796E-06 | -1.339705E-09 | 4.409286E-14 | -2.394721E-18 |
| 2 | 0 | -2.30279E-05 | 2.589581E-08 | 1.589886E-11 | 3.293961E-14 |
| 3 | 0 | 2.494173E-05 | -2.240256E-08 | 7.427334E-12 | 9.021052E-15 |
| 4 | 0 | 9.560846E-05 | -6.662419E-07 | -6.536767E-09 | 1.838658E-10 |
| 5 | 78.63171 | -1.209355E-04 | -3.207299E-07 | 1.077777E-08 | -6.81615E-11 |
| 6 | -4.823853 | -1.299938E-04 | 9.851989E-07 | -6.266384E-09 | 6.526565E-12 |
| 8 | -15.60618 | 1.253604E-03 | -7.863244E-05 | 3.372428E-06 | -1.010607E-07 |
| 9 | 0.3163401 | 2.647003E-03 | -1.936E-04 | 6.959131E-06 | -1.143419E-07 |
| 10 | 0 | 1.302192E-03 | -1.674594E-04 | 6.869099E-06 | -7.655374E-08 |
| 11 | -0.2150698 | -3.782007E-03 | 6.098017E-05 | -6.29211E-08 | -2.420471E-08 |
| 12 | -0.07709144 | -2.751315E-03 | 4.948233E-05 | 4.567442E-07 | -9.587696E-08 |
| 13 | 0.3672865 | -5.207225E-04 | 2.677209E-05 | -8.972603E-08 | -1.241054E-08 |
| 14 | 0.198263 | -5.584642E-05 | -6.710895E-05 | 6.813027E-06 | -9.729343E-08 |
| 15 | 5.502533 | 8.575613E-04 | -6.401309E-05 | 5.712426E-06 | -8.137282E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5476 | mm | 0.0102 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -21.134 | mm | 0.169 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.921 | mm | 0.111 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.018 | mm | 0.192 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.466 | mm | 0.0757 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.474 | mm | 0.0518 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.889 | mm | 0.0551 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -21.813 | mm | 0.175 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 24.2296): patent's element focal length is at the 555
  nm reference; the printed index 2.002 is the d-line value.
- **Doubtful values** `f_element5` (calculated -6.53087), `f_element7` (calculated -22.0025):
  patent's element focal length is at the 555 nm reference; the printed index 1.661 is the d-line
  value.
