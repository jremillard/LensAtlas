# Miniature camera lens, 4 elements, 1.33 mm, f/2.25

- lens: US8896937B1/embodiment-5
- source: US8896937B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- f_number: 2.25
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens assembly
and image capturing device". It has 4 elements and 8 aspheric surfaces. The focal length is 1.33 mm
at f/2.25, with a half field of 43.5 degrees.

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
| 1 | infinity | -0.006 | air | stop |
| 2 | 1.626 | 0.338 | 1.542 / 62.9 | element 1, asphere |
| 3 | -0.998 | 0.185 | air | asphere |
| 4 | -0.514 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.91 | 0.03 | air | asphere |
| 6 | -0.806 | 0.334 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.436 | 0.03 | air | asphere |
| 8 | 0.577 | 0.21 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.34 | 0.42 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.177 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.1184 | -7.4737E-01 | -2.4987E-01 | -5.986E+01 | 3.6155E+01 | 0 | 0 | 0 |
| 3 | -3.9906 | -2.3852E+00 | 3.6883E+00 | -4.0817E+01 | 7.6774E+01 | 0 | 0 | 0 |
| 4 | -11.354 | -9.4453E+00 | 7.1538E+01 | -2.1755E+02 | -7.9003E+02 | 8.3322E+03 | -1.7507E+04 | 0 |
| 5 | -26.04 | 1.885E+00 | -3.9635E+01 | 3.2246E+02 | -1.3713E+03 | 2.9114E+03 | -2.4459E+03 | 0 |
| 6 | 0.13419 | 8.9418E+00 | -8.3021E+01 | 4.9341E+02 | -1.8318E+03 | 4.178E+03 | -5.2572E+03 | 2.6696E+03 |
| 7 | -5.3272 | -2.442E+00 | 1.8778E+01 | -6.7652E+01 | 2.3821E-01 | 8.0443E+02 | -2.0512E+03 | 1.5428E+03 |
| 8 | -4.6648 | -2.9494E-01 | -1.7262E+00 | 3.0695E+00 | 1.341E+00 | -7.0441E+00 | 6.2124E+00 | -1.8336E+00 |
| 9 | -3.6411 | -3.6458E-01 | -6.4441E-01 | 2.3928E+00 | -3.5202E+00 | 2.8294E+00 | -1.2041E+00 | 2.109E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.32 | mm | 0.0186 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.32 | mm | 0.0106 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.22 | mm | 0.0178 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
