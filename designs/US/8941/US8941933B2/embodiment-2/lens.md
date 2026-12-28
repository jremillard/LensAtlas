# Miniature camera lens, 4 elements, 1.48 mm, f/2.43

- lens: US8941933B2/embodiment-2
- source: US8941933B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.48
- f_number: 2.43
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing system". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.48 mm at f/2.43, with a half field of
34.9 degrees.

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
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop |
| 2 | 0.597 | 0.283 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.534 | 0.171 | air | asphere |
| 4 | -1.159 | 0.19 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.466 | 0.062 | air | asphere |
| 6 | 3.917 | 0.239 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.666 | 0.025 | air | asphere |
| 8 | 0.942 | 0.226 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.401 | 0.25 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.34256 | -3.8114E-01 | -2.2388E+00 | 4.682E+01 | -4.5015E+02 | 0 | 0 | 0 |
| 3 | 90 | -6.3349E-01 | -2.1567E+01 | 2.7841E+02 | -1.8784E+03 | 0 | 0 | 0 |
| 4 | -90 | -1.2924E+01 | 2.0911E+02 | -2.7391E+03 | 2.1348E+04 | -7.1686E+04 | 0 | 0 |
| 5 | -90 | -5.976E+00 | 3.397E+01 | -1.7623E+02 | 1.0544E+03 | -2.072E+03 | 0 | 0 |
| 6 | -5.838 | 3.1378E+00 | -1.1159E+02 | 1.8257E+03 | -1.8688E+04 | 1.1079E+05 | -3.5079E+05 | 4.5668E+05 |
| 7 | -9.9597 | -1.8084E-01 | 2.8146E+01 | -1.8994E+02 | 5.2156E+02 | -6.9132E+02 | 4.1833E+02 | -9.2117E+01 |
| 8 | -0.96381 | -6.6654E+00 | 3.4975E+01 | -8.1216E+01 | 4.4393E+01 | 1.0699E+02 | -1.2785E+02 | 8.2709E+00 |
| 9 | -5.2976 | -3.3552E+00 | 1.5657E+01 | -5.3915E+01 | 1.285E+02 | -1.9526E+02 | 1.6196E+02 | -5.3997E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.48 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.28 | mm | 0.0102 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.48 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.08 | mm | 0.00864 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.53 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
