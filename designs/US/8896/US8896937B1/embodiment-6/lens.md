# Miniature camera lens, 4 elements, 1.34 mm, f/2.45

- lens: US8896937B1/embodiment-6
- source: US8896937B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.34
- f_number: 2.45
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens assembly
and image capturing device". It has 4 elements and 8 aspheric surfaces. The focal length is 1.34 mm
at f/2.45, with a half field of 43.5 degrees.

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
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.008 | air | stop |
| 2 | 1.465 | 0.315 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.079 | 0.177 | air | asphere |
| 4 | -0.559 | 0.13 | 1.634 / 23.8 | element 2, asphere |
| 5 | -1.137 | 0.033 | air | asphere |
| 6 | -0.972 | 0.38 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.437 | 0.032 | air | asphere |
| 8 | 0.623 | 0.227 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.333 | 0.42 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.134 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 7.9108 | -1.2651E+00 | -3.6542E+00 | -4.4135E+01 | -7.9372E+01 | 0 | 0 | 0 |
| 3 | -4.667 | -2.5911E+00 | 1.563E+00 | -3.2291E+01 | 4.5918E+01 | 0 | 0 | 0 |
| 4 | -11.616 | -9.5775E+00 | 6.8649E+01 | -1.8659E+02 | -8.5143E+02 | 8.3322E+03 | -1.7507E+04 | 0 |
| 5 | -12.229 | 1.9451E+00 | -3.8588E+01 | 3.2246E+02 | -1.3688E+03 | 2.9114E+03 | -2.4459E+03 | 0 |
| 6 | 0.50888 | 7.197E+00 | -6.5905E+01 | 3.3867E+02 | -9.0411E+02 | 1.225E+03 | -5.973E+02 | -1.8033E+02 |
| 7 | -5.3272 | -2.5843E+00 | 1.6305E+01 | -4.2343E+01 | -1.3428E+02 | 1.1282E+03 | -2.0464E+03 | 9.2343E+02 |
| 8 | -4.6648 | -1.1771E+00 | 1.3164E-01 | -6.4204E-01 | 7.345E+00 | -1.2987E+01 | 9.9727E+00 | -3.0573E+00 |
| 9 | -3.6411 | -8.2441E-01 | 2.7481E-01 | 2.1776E+00 | -6.3554E+00 | 8.1342E+00 | -5.166E+00 | 1.3024E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.34 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.84 | mm | 0.0147 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
