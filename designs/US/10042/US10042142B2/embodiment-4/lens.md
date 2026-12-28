# Miniature camera lens, 3 elements, 6.416 mm, f/1

- lens: US10042142B2/embodiment-4
- source: US10042142B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.416
- f_number: 1
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 6.416 mm at
f/1, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.501 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.046347377 | 8 | 1.661 / 20.4 | element 1, asphere |
| 2 | 3.535356657 | 13.117 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 27.0379288 | 8.479 | 1.565 / 58 | element 2, asphere |
| 5 | -11.37099983 | 3.031 | air | asphere |
| 6 | 5.582541551 | 7.396 | 1.565 / 58 | element 3, asphere |
| 7 | -8.475880889 | 0.45 | air | asphere |
| 8 | infinity | 0.85 | 1.517 / 64.13 |  |
| 9 | infinity | 0.757 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.4740306 | -1.63208E-06 | 1.255194E-06 | -2.867328E-09 | -3.096405E-11 |
| 2 | -1.388774 | 1.71365E-03 | 9.695906E-05 | -3.764289E-06 | 5.979364E-08 |
| 4 | 31.63361 | -9.42204E-04 | -1.968554E-05 | -5.626586E-07 | -2.742033E-08 |
| 5 | 1.984431 | -1.100055E-03 | 4.092379E-05 | -1.063916E-06 | 1.276217E-08 |
| 6 | -4.1617 | 1.285234E-03 | -3.727048E-05 | 8.400997E-07 | -9.724898E-09 |
| 7 | -30.871 | 2.157359E-03 | -9.056699E-05 | 1.970224E-06 | -2.345972E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.416 | mm | 0.0257 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -32.55 | mm | 0.26 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.35 | mm | 0.123 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.33 | mm | 0.0586 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.501 deg | 4.5 | mm | 0.09 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, distance to the image.
