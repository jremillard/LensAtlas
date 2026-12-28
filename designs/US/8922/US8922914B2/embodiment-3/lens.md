# Miniature camera lens, 4 elements, 1.36 mm, f/2.05

- lens: US8922914B2/embodiment-3
- source: US8922914B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.36
- f_number: 2.05
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.36 mm at f/2.05, with a half field
of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop |
| 2 | 0.683 | 0.325 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.097 | 0.092 | air | asphere |
| 4 | -4.336 | 0.19 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.808 | 0.05 | air | asphere |
| 6 | -1.181 | 0.357 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.329 | 0.025 | air | asphere |
| 8 | 1.249 | 0.2 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.314 | 0.26 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.186 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19151 | 1.7499E-01 | -3.2119E+00 | 5.6863E+01 | -3.0998E+02 | 0 | 0 | 0 |
| 3 | -5.1601 | -4.5973E-01 | -2.3537E+01 | 1.8187E+02 | -8.9745E+02 | 0 | 0 | 0 |
| 4 | 90.039 | -1.6654E+00 | -4.5013E+01 | 2.2015E+02 | 1.4456E+02 | -2.7762E+03 | 0 | 0 |
| 5 | 67.63 | 1.5803E+00 | -1.6946E+01 | -1.6129E+01 | 2.9724E+02 | -5.0906E+02 | 0 | 0 |
| 6 | 5.5104 | 4.4097E+00 | -7.7799E+00 | 9.5104E+01 | -1.8623E+03 | 1.19E+04 | -2.8341E+04 | 1.5606E+04 |
| 7 | -2.9975 | -1.0244E+00 | -3.6133E+00 | 8.3577E+01 | -1.1739E+02 | -3.4555E+02 | 2.1688E+02 | 9.9668E+02 |
| 8 | -5.7477 | -3.9633E+00 | 2.0411E+01 | -6.6294E+01 | 1.3457E+02 | -1.6995E+02 | 1.4221E+02 | -6.9067E+01 |
| 9 | -5.2116 | -2.0717E+00 | 9.2174E+00 | -2.9761E+01 | 6.2884E+01 | -8.3671E+01 | 6.2288E+01 | -1.9488E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.36 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.54 | mm | 0.0123 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.54 | mm | 0.0283 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.73 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.83 | mm | 0.00664 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
