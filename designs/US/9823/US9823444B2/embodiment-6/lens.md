# Wide-angle lens, 5 elements, 1.275 mm, f/1.8

- lens: US9823444B2/embodiment-6
- source: US9823444B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.275
- f_number: 1.8
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 8 aspheric surfaces. The focal length is 1.275 mm at f/1.8,
with a half field of 100 degrees.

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
| 1 | 48.69976 | 2.172658 | 1.617998 / 63.3959 | element 1 |
| 2 | 9.12535 | 1.948887 | air |  |
| 3 | 7.78438 | 1.451653 | 1.565 / 58 | element 2, asphere |
| 4 | 1.92127 | 6.789355 | air | asphere |
| 5 | 3.25516 | 1.461703 | 1.565 / 58 | element 3, asphere |
| 6 | -16.6761 | 0.975439 | air | asphere |
| 7 | infinity | 0.057715 | air | stop |
| 8 | 10.18345 | 1.438462 | 1.565 / 58 | element 4, asphere |
| 9 | -1.6116 | 0.05 | air | asphere |
| 10 | -211.233 | 0.527661 | 1.65 / 21.4 | element 5, asphere |
| 11 | 2.65676 | 0.5 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 0.999897 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.491219 | 9.7471E-05 | -7.67931E-06 | -1.56151E-07 | -5.05246E-09 | 2.56374E-10 | -2.71912E-12 |
| 4 | -0.806365 | 6.69612E-04 | 2.04302E-05 | -8.99108E-06 | -6.94272E-07 | -3.32342E-08 | 4.45177E-10 |
| 5 | -0.515402 | -2.76164E-03 | 6.35616E-04 | -1.28165E-04 | 5.39798E-05 | -1.68483E-08 | 1.04032E-15 |
| 6 | -4.073799 | 7.95025E-03 | 1.06075E-03 | -8.02259E-05 | 1.52985E-04 | 2.49661E-08 | 2.38721E-15 |
| 8 | 24.275531 | -7.31035E-03 | -5.57048E-03 | 4.16565E-03 | -1.41599E-02 | 2.4989E-08 | 4.36061E-09 |
| 9 | -5.226879 | -6.03147E-02 | -3.29659E-02 | 2.93955E-02 | -1.10122E-02 | 8.37106E-09 | -1.04306E-09 |
| 10 | 0 | -4.75465E-02 | -5.67368E-02 | 2.96813E-02 | -9.37602E-03 | -1.77469E-09 | -4.28806E-10 |
| 11 | -10.492506 | -1.89985E-02 | -3.59276E-03 | 2.00042E-03 | -2.55987E-04 | -7.24727E-08 | -9.16929E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.27501 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.5073 | mm | 0.148 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.94336 | mm | 0.0395 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.93623 | mm | 0.0395 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.56823 | mm | 0.0205 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.99913 | mm | 0.032 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, aspheric terms.
- **Doubtful value** `f_element5` (calculated -4.03263): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
