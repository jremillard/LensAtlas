# Wide-angle lens, 6 elements, 3.17 mm, f/2

- lens: US8711492B2/embodiment-7
- source: US8711492B2
- example: Embodiment 7, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.17
- f_number: 2
- half_field_deg: 79.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Monofocal photographing lens
assembly". It has 6 elements and 6 aspheric surfaces. The focal length is 3.17 mm at f/2, with a
half field of 79.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.716 | 0.979 | 1.713 / 53.9 | element 1 |
| 2 | 2.624 | 2.089 | air |  |
| 3 | 12.726 | 3.8 | 1.634 / 23.8 | element 2, asphere |
| 4 | 39.635 | 0.098 | air | asphere |
| 5 | infinity | 0.224 | air | stop |
| 6 | 18.339 | 2.967 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.039 | 0.627 | air | asphere |
| 8 | 4.683 | 0.745 | 1.65 / 21.4 | element 4, asphere |
| 9 | 2.424 | 0.562 | air | asphere |
| 10 | 7.343 | 0.6 | 1.847 / 23.8 | element 5 |
| 11 | 5.354 | 0.01 | air |  |
| 12 | 5.354 | 3.8 | 1.729 / 54.7 | element 6 |
| 13 | -10.197 | 1 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.2 |  |
| 17 | infinity | 2.156 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 17 | 4.0441E-04 | 3.8426E-04 | -8.6446E-05 | 1.1512E-05 | 9.0564E-22 |
| 4 | 13 | 2.7541E-03 | -3.248E-04 | -1.9008E-05 | 3.6849E-05 | 9.0564E-22 |
| 6 | -2.067 | -1.2185E-03 | -8.9445E-04 | -1.0984E-05 | 1.4234E-05 | 0 |
| 7 | -0.42227 | 3.7043E-03 | -4.3759E-04 | 1.2484E-05 | -2.17E-06 | 0 |
| 8 | -13.605 | -3.3786E-03 | 1.2189E-04 | -4.4526E-06 | 6.1548E-07 | 7.9386E-21 |
| 9 | -4.1153 | -1.5655E-04 | 1.7091E-05 | 5.4437E-06 | -1.4187E-07 | 7.9346E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.17 | mm | 0.0127 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.86 | mm | 0.0309 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 28.03 | mm | 0.224 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.12 | mm | 0.041 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.89 | mm | 0.0711 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -27.09 | mm | 0.217 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.37 | mm | 0.043 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
