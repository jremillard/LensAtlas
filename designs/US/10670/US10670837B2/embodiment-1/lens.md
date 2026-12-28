# Miniature camera lens, 7 elements, 4.29 mm, f/1.66

- lens: US10670837B2/embodiment-1
- source: US10670837B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.29
- f_number: 1.66
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 4.29 mm at f/1.66, with a half field of 42.2 degrees.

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
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.469 | air | stop |
| 2 | 2.06 | 0.653 | 1.545 / 56 | element 1, asphere |
| 3 | 29.812 | 0.038 | air | asphere |
| 4 | 9.592 | 0.2 | 1.614 / 26 | element 2, asphere |
| 5 | 3.46 | 0.506 | air | asphere |
| 6 | -44.098 | 0.335 | 1.669 / 19.5 | element 3, asphere |
| 7 | 49.061 | 0.178 | air | asphere |
| 8 | -16.387 | 0.677 | 1.544 / 56 | element 4, asphere |
| 9 | -2.604 | 0.065 | air | asphere |
| 10 | 2.256 | 0.201 | 1.584 / 28.2 | element 5, asphere |
| 11 | 1.688 | 0.48 | air | asphere |
| 12 | 7.409 | 0.485 | 1.544 / 56 | element 6, asphere |
| 13 | -13.227 | 0.89 | air | asphere |
| 14 | -23.424 | 0.475 | 1.566 / 37.4 | element 7, asphere |
| 15 | 2.231 | 0.28 | air | asphere |
| 16 | infinity | 0.1 | 1.517 / 64.2 |  |
| 17 | infinity | 0.089 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1822 | -1.0097E-03 | 8.3411E-03 | -1.1333E-02 | 8.4114E-03 | -2.2674E-03 | 0 | 0 |
| 3 | -54.202 | -5.2454E-02 | 1.2815E-01 | -1.3596E-01 | 8.1635E-02 | -2.6408E-02 | 3.4945E-03 | 0 |
| 4 | -22.678 | -9.1741E-02 | 1.8725E-01 | -1.7844E-01 | 9.2284E-02 | -2.2687E-02 | 2.0759E-03 | 0 |
| 5 | -20.102 | 1.483E-02 | 3.24E-02 | -2.3782E-02 | 6.083E-03 | -2.2436E-03 | 2.7525E-03 | 0 |
| 6 | 90 | -7.1391E-02 | -1.77E-02 | 3.2496E-02 | -3.6513E-02 | 1.5373E-02 | 0 | 0 |
| 7 | -90 | -6.6588E-02 | 2.3424E-02 | -2.8906E-02 | 1.2792E-02 | -4.1319E-05 | 0 | 0 |
| 8 | 4.6704 | -8.1182E-04 | 2.7519E-02 | -4.16E-02 | 1.7891E-02 | -2.3804E-03 | 0 | 0 |
| 9 | -3.3605 | 4.1084E-02 | -3.8095E-02 | 1.4677E-02 | -5.1266E-03 | 8.731E-04 | 0 | 0 |
| 10 | -11.722 | 2.4954E-02 | -2.6051E-02 | 6.6617E-03 | -1.1727E-03 | 9.9519E-05 | 0 | 0 |
| 11 | -7.6491 | 1.3158E-02 | -1.6829E-02 | 4.0937E-03 | -4.1427E-04 | 1.5333E-05 | 0 | 0 |
| 12 | -18.251 | 4.6589E-02 | -3.1023E-02 | 8.9572E-03 | -1.5449E-03 | 1.6413E-04 | -9.7957E-06 | 2.4881E-07 |
| 13 | -17.885 | 5.9671E-02 | -2.9986E-02 | 8.1869E-03 | -1.4171E-03 | 1.5328E-04 | -9.2732E-06 | 2.3589E-07 |
| 14 | 43.728 | -8.5522E-02 | 1.8647E-02 | -1.4799E-03 | 4.1805E-05 | 0 | 0 | 0 |
| 15 | -8.6029 | -3.3037E-02 | 6.9073E-03 | -7.732E-04 | 2.2106E-05 | 1.736E-06 | -8.9684E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.29 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.03 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.93 | mm | 0.0714 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -34.67 | mm | 0.277 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.59 | mm | 0.0447 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.21 | mm | 0.106 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.8 | mm | 0.0704 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
