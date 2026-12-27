# Miniature camera lens, 6 elements, 4.577 mm

- lens: US9563037B2/embodiment-2
- source: US9563037B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.577
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.577 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.44663 | air | stop |
| 2 | 2.12918 | 0.635357 | 1.565 / 58 | element 1, asphere |
| 3 | 15.77916 | 0.145172 | air | asphere |
| 4 | 4.81692 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.50006 | 0.543791 | air | asphere |
| 6 | -71.1728 | 0.603544 | 1.565 / 58 | element 3, asphere |
| 7 | -3.05357 | 0.134997 | air | asphere |
| 8 | -2.04825 | 0.23 | 1.565 / 54.5 | element 4, asphere |
| 9 | -4.01851 | 0.65448 | air | asphere |
| 10 | 6.83464 | 0.757602 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.46963 | 0.550511 | air | asphere |
| 12 | -2.87362 | 0.40325 | 1.543 / 56.5 | element 6, asphere |
| 13 | 2.65287 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.321122 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.167685 | 1.90969E-03 | 2.40417E-03 | -1.68929E-03 | 1.13822E-03 | 0 | 0 |
| 3 | -30.030587 | -9.00113E-03 | 1.16053E-02 | -2.07961E-03 | -3.37408E-04 | 0 | 0 |
| 4 | -50 | -1.94673E-02 | 1.89795E-02 | -1.36101E-04 | -3.1408E-03 | 0 | 0 |
| 5 | -9.286212 | 1.4467E-02 | 2.19064E-02 | -5.39403E-03 | 2.17582E-03 | 0 | 0 |
| 6 | 42.768973 | -3.48024E-02 | -9.68222E-03 | -1.58913E-03 | -1.10796E-05 | 0 | 0 |
| 7 | 3.028528 | 5.31382E-03 | 5.38902E-04 | -2.91045E-03 | 9.38595E-04 | 0 | 0 |
| 8 | -2.819481 | 1.12598E-02 | 3.84427E-03 | 1.11007E-03 | -7.76004E-04 | 0 | 0 |
| 9 | -1.535629 | -1.96408E-03 | 2.79881E-03 | 4.61256E-04 | -8.24932E-06 | -1.58604E-06 | 5.79904E-07 |
| 10 | -37.321386 | -6.72665E-03 | 2.37051E-04 | -8.40096E-05 | -2.74462E-05 | 4.06594E-07 | 1.48778E-07 |
| 11 | -7.329203 | 7.04907E-04 | 1.96129E-04 | -8.30212E-05 | -3.00279E-06 | 0 | 0 |
| 12 | -0.208154 | -5.9537E-03 | 2.17452E-04 | 1.84825E-04 | 1.483E-05 | 8.08179E-08 | -1.56333E-07 |
| 13 | -16.73806 | -1.20439E-02 | 9.0759E-04 | -7.20162E-05 | -2.02896E-06 | 9.89105E-08 | -4.86052E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5773 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.2843 | mm | 0.0343 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.322 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.6288 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.7193 | mm | 0.0618 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.4333 | mm | 0.0275 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.4768 | mm | 0.0198 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
