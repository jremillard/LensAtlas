# Wide-angle lens, 6 elements, 2.34 mm, f/2.8

- lens: US10048466B2/embodiment-5
- source: US10048466B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.34
- f_number: 2.8
- half_field_deg: 72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 6 aspheric surfaces.
The focal length is 2.34 mm at f/2.8, with a half field of 72 degrees.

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
| 1 | 19.818 | 0.6 | 1.729 / 54.5 | element 1, asphere |
| 2 | 3.46 | 10.621 | air | asphere |
| 3 | -20.274 | 2.373 | 1.634 / 23.8 | element 2, asphere |
| 4 | -119.178 | 0.1 | air | asphere |
| 5 | 5.975 | 3.623 | 1.847 / 23.8 | element 3 |
| 6 | 4.225 | 0.188 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 4.867 | 2.004 | 1.754 / 52.3 | element 4 |
| 9 | 47.132 | 0.1 | air |  |
| 10 | 4.509 | 3.728 | 1.62 / 60.3 | element 5 |
| 11 | -4.065 | 0.105 | air |  |
| 12 | -4.66 | 0.657 | 1.66 / 20.4 | element 6, asphere |
| 13 | 24.724 | 1.198 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.2 |  |
| 15 | infinity | 1.758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -20 | -7.0923E-05 | 4.2746E-07 | 0 |
| 2 | -0.54472 | 3.8703E-05 | 4.0392E-06 | 0 |
| 3 | -2.1422 | 1.1893E-03 | 2.5436E-05 | -8.0168E-07 |
| 4 | 10 | 1.3894E-03 | 4.0834E-05 | -9.1947E-07 |
| 12 | 2.4097 | -6.6717E-03 | 1.3094E-03 | 0 |
| 13 | -20 | -3.0151E-03 | 1.3599E-03 | -3.8791E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.34 | mm | 0.00936 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.84 | mm | 0.0467 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -38.89 | mm | 0.311 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -337.59 | mm | 2.7 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.06 | mm | 0.0565 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.89 | mm | 0.0471 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
