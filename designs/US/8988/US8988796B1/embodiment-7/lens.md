# Wide-angle lens, 4 elements, 1.57 mm, f/2.05

- lens: US8988796B1/embodiment-7
- source: US8988796B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.57
- f_number: 2.05
- half_field_deg: 48.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.57 mm at f/2.05, with a half field of 48.5 degrees.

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
- Half field: 48.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.052 | air | stop |
| 2 | 1.142 | 0.279 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.008 | 0.159 | air | asphere |
| 4 | -4.075 | 0.614 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.608 | 0.142 | air | asphere |
| 6 | -0.255 | 0.23 | 1.634 / 23.8 | element 3, asphere |
| 7 | -0.487 | 0.03 | air | asphere |
| 8 | 0.636 | 0.414 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.998 | 0.5 | air | asphere |
| 10 | infinity | 0.175 | 1.517 / 64.2 |  |
| 11 | infinity | 0.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.54318 | 1.1275E-01 | -1.435E+00 | 6.0529E+00 | 4.7148E+01 | -1.4571E+02 | -3.8164E+03 | 1.5882E+04 |
| 3 | 69.324 | -3.4138E-01 | -2.7321E+00 | 2.074E+01 | -7.0776E+01 | -1.4998E+03 | 1.2389E+04 | -2.9058E+04 |
| 4 | 60.179 | -6.6571E-01 | 4.9846E-01 | -4.5807E+00 | -1.7027E+02 | 1.213E+03 | -4.4615E+03 | 6.2425E+03 |
| 5 | -0.48138 | -8.5384E-02 | -6.6518E-01 | -2.1554E-01 | -7.9977E+00 | 2.5638E+01 | -4.3167E+01 | 7.2938E+01 |
| 6 | -1.1103 | 5.4423E+00 | -3.5666E+01 | 1.3446E+02 | -2.5131E+02 | -7.3665E+01 | 1.1117E+03 | -1.26E+03 |
| 7 | -3.0258 | 4.5345E-01 | -4.9768E+00 | 1.9752E+01 | -4.2912E+01 | 5.3544E+01 | -3.5702E+01 | 1.0063E+01 |
| 8 | -0.93042 | -7.7223E-01 | 9.4468E-01 | -1.3669E+00 | 1.1409E+00 | -5.2307E-01 | 1.2365E-01 | -1.1645E-02 |
| 9 | -5.1455 | 7.02E-01 | -1.585E+00 | 1.7028E+00 | -1.1082E+00 | 4.3302E-01 | -9.2838E-02 | 8.3092E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.57 | mm | 0.00628 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.24 | mm | 0.00992 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.37 | mm | 0.011 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
