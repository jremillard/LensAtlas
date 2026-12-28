# Miniature camera lens, 5 elements, 6.17 mm, f/1.27

- lens: US12306465B2/embodiment-8
- source: US12306465B2
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.17
- f_number: 1.27
- half_field_deg: 26.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
head-mounted device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.17 mm at
f/1.27, with a half field of 26.4 degrees.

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
- Half field: 26.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.422 | air | stop |
| 2 | 6.09 | 1.848 | 1.544 / 56 | element 1, asphere |
| 3 | 6.0615 | 0.562 | air | asphere |
| 4 | -19.1883 | 1 | 1.713 / 12.4 | element 2, asphere |
| 5 | 189.741 | 0.37 | air | asphere |
| 6 | 3.4232 | 2.655 | 1.744 / 44.8 | element 3, asphere |
| 7 | -30.5389 | 0.319 | air | asphere |
| 8 | -3.1216 | 1 | 1.66 / 20.4 | element 4, asphere |
| 9 | -7.6231 | 0.1 | air | asphere |
| 10 | 3.0609 | 1.415 | 1.731 / 40.5 | element 5, asphere |
| 11 | 3.2837 | 0.982 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.967 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.77885 | -2.34823E-03 | -6.02322E-05 | 3.34579E-06 | -1.12198E-06 | -6.4871E-08 | 0 |
| 3 | -12.181 | -1.61695E-03 | -6.50826E-04 | 4.53027E-05 | -3.67063E-06 | 1.0509E-07 | 0 |
| 4 | 22.6421 | -5.18382E-04 | -5.87335E-04 | 8.79557E-05 | -5.34013E-06 | 9.67999E-08 | 0 |
| 5 | 50 | -4.10634E-03 | -2.67111E-04 | 7.69259E-05 | -5.06885E-06 | 9.70349E-08 | 0 |
| 6 | -1.03977 | -3.40438E-03 | 2.93929E-04 | -3.21158E-05 | 8.79355E-07 | 5.35176E-09 | 0 |
| 7 | 48.5149 | -2.11082E-03 | 1.80902E-04 | -1.32922E-05 | 5.98695E-07 | 1.50965E-09 | 0 |
| 8 | -7.55336 | 8.63389E-03 | -4.52053E-04 | -4.37924E-06 | 1.88939E-06 | -8.88243E-08 | 2.20989E-09 |
| 9 | -50 | 1.70535E-02 | -1.73794E-04 | 1.09058E-04 | -2.49983E-05 | 8.24004E-07 | 2.51355E-08 |
| 10 | -0.673154 | -9.39669E-03 | -2.27836E-04 | 3.0227E-04 | -7.31518E-05 | 7.65641E-06 | -3.17343E-07 |
| 11 | -4.11304 | 2.84384E-04 | 1.76798E-04 | -1.0289E-04 | 9.12046E-06 | -1.09219E-07 | -2.19824E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.17 | mm | 0.0247 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 108.96 | mm | 0.872 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -24.39 | mm | 0.195 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.28 | mm | 0.0342 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.79 | mm | 0.0703 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.77 | mm | 0.134 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
