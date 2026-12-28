# Wide-angle lens, 6 elements, 2.46 mm, f/2.8

- lens: US10048466B2/embodiment-2
- source: US10048466B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.46
- f_number: 2.8
- half_field_deg: 67
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 6 aspheric surfaces.
The focal length is 2.46 mm at f/2.8, with a half field of 67 degrees.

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
- Half field: 67.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.654 | 1.63 | 1.729 / 54.5 | element 1, asphere |
| 2 | 3.674 | 4.841 | air | asphere |
| 3 | -46.117 | 2.373 | 1.634 / 23.8 | element 2, asphere |
| 4 | 21.681 | 0.1 | air | asphere |
| 5 | 6.513 | 4 | 1.847 / 23.8 | element 3 |
| 6 | 6.093 | 0.143 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 6.291 | 2.273 | 1.754 / 52.3 | element 4 |
| 9 | -11.24 | 0.1 | air |  |
| 10 | 4.871 | 3.147 | 1.62 / 60.3 | element 5 |
| 11 | -4.953 | 0.114 | air |  |
| 12 | -5.253 | 0.6 | 1.66 / 20.4 | element 6, asphere |
| 13 | 15.034 | 1.23 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.2 |  |
| 15 | infinity | 1.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -20 | 3.5315E-04 | -2.1072E-06 | 0 |
| 2 | 0.027145 | -8.2479E-04 | -2.297E-05 | 0 |
| 3 | 10 | -7.5376E-04 | 1.571E-05 | 9.9717E-06 |
| 4 | -20 | 1.1516E-03 | 3.4379E-05 | 1.2408E-05 |
| 12 | 2.0434 | -2.1845E-03 | 3.6623E-04 | 0 |
| 13 | -9.6758 | 2.4897E-03 | 4.2348E-04 | -8.4241E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.46 | mm | 0.00984 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.71 | mm | 0.0377 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.95 | mm | 0.184 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 33.14 | mm | 0.265 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.67 | mm | 0.0454 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.83 | mm | 0.0466 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
