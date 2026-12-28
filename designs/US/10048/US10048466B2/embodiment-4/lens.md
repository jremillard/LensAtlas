# Wide-angle lens, 6 elements, 2.45 mm, f/2.8

- lens: US10048466B2/embodiment-4
- source: US10048466B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.45
- f_number: 2.8
- half_field_deg: 72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 8 aspheric surfaces.
The focal length is 2.45 mm at f/2.8, with a half field of 72 degrees.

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
- Half field: 72.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.873 | 3.957 | 1.729 / 54.5 | element 1, asphere |
| 2 | 2.45 | 2.672 | air | asphere |
| 3 | 36.364 | 2.373 | 1.634 / 23.8 | element 2, asphere |
| 4 | 6.987 | 0.552 | air | asphere |
| 5 | 8.374 | 3.957 | 1.847 / 23.8 | element 3 |
| 6 | 8.049 | 0.077 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.996 | 2.728 | 1.754 / 52.3 | element 4 |
| 9 | -7.02 | 0.1 | air |  |
| 10 | 3.833 | 1.988 | 1.62 / 60.3 | element 5, asphere |
| 11 | -6.6 | 0.118 | air | asphere |
| 12 | 80.535 | 0.425 | 1.66 / 20.4 | element 6, asphere |
| 13 | 3.518 | 1.143 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.2 |  |
| 15 | infinity | 1.348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -3.4227 | -3.2557E-04 | 2.7542E-06 | 0 |
| 2 | -0.85267 | 1.1251E-03 | 2.6011E-04 | 0 |
| 3 | 10 | 1.5052E-03 | -1.9044E-04 | -9.4086E-06 |
| 4 | 2.4894 | 2.8515E-03 | -3.594E-04 | 1.5459E-05 |
| 10 | -0.77603 | -5.8409E-04 | -2.9489E-04 | 0 |
| 11 | -0.18274 | -2.4204E-03 | 6.2427E-04 | 0 |
| 12 | -20 | -8.6194E-03 | 1.9032E-03 | -4.3541E-05 |
| 13 | -0.83346 | 2.689E-03 | 1.9287E-03 | -1.2633E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.45 | mm | 0.0098 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.76 | mm | 0.0461 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.08 | mm | 0.113 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 53.46 | mm | 0.428 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.71 | mm | 0.0377 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.22 | mm | 0.0338 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.59 | mm | 0.0447 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
