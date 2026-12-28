# Miniature camera lens, 5 elements, 3.42 mm, f/2.12

- lens: US10185128B2/embodiment-2
- source: US10185128B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 2.12
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.42 mm at f/2.12, with a half field of 40.6 degrees.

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
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.545 | 0.613 | 1.544 / 55.9 | element 1, asphere |
| 3 | 10.1 | 0.035 | air | asphere |
| 4 | 12.886 | 0.21 | 1.633 / 23.4 | element 2, asphere |
| 5 | 5.756 | 0.396 | air | asphere |
| 6 | -100 | 0.21 | 1.671 / 19.3 | element 3, asphere |
| 7 | 8.186 | 0.211 | air | asphere |
| 8 | -3.307 | 0.976 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.716 | 0.03 | air | asphere |
| 10 | 10.669 | 0.513 | 1.534 / 55.9 | element 5, asphere |
| 11 | 0.742 | 0.4 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.76 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.5417 | 1.2741E-01 | -3.1465E-02 | -3.5328E-01 | 9.17E-01 | -1.29E+00 | 6.4211E-01 | 0 |
| 3 | 9.6813 | -5.1557E-01 | 9.2083E-01 | -3.6607E-01 | -1.7412E+00 | 2.8151E+00 | -1.2861E+00 | 0 |
| 4 | 90 | -4.8658E-01 | 1.3358E+00 | -7.2842E-01 | -1.8382E+00 | 3.5623E+00 | -1.6719E+00 | 0 |
| 5 | -10.101 | -1.1097E-01 | 6.1732E-01 | -8.4886E-01 | 7.4996E-01 | -7.9608E-01 | 6.9775E-01 | 0 |
| 6 | -42.638 | -4.407E-01 | -1.4493E-01 | 8.3308E-02 | 8.9041E-01 | -2.6969E+00 | 1.6419E+00 | 0 |
| 7 | -22.054 | -2.7756E-01 | -2.508E-01 | 4.1718E-01 | 3.9865E-01 | -1.2768E+00 | 9.9122E-01 | -2.2535E-01 |
| 8 | -31.417 | -4.9583E-02 | 6.9838E-02 | -1.2144E+00 | 3.0429E+00 | -3.2073E+00 | 1.611E+00 | -3.2057E-01 |
| 9 | -3.5461 | -1.1486E-01 | -1.2111E-01 | 2.5426E-01 | -2.9814E-01 | 2.1033E-01 | -6.8406E-02 | 7.5645E-03 |
| 10 | -99 | -8.0452E-02 | -2.0337E-01 | 2.78E-01 | -1.645E-01 | 5.2808E-02 | -8.8386E-03 | 6.02E-04 |
| 11 | -5.603 | -1.0847E-01 | 4.3416E-02 | -1.2268E-02 | 1.9402E-03 | -1.3508E-04 | -4.3673E-06 | 9.3545E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0137 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.63 | mm | 0.133 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.27 | mm | 0.0902 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.52 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
