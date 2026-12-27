# Miniature camera lens, 5 elements, 2.67 mm

- lens: US9835828B2/embodiment-4
- source: US9835828B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.67
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 8 aspheric surfaces. The focal length is 2.67 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.20661 | 7.779928 | 1.7725 / 49.62 | element 1 |
| 2 | 7.42868 | 15.33653 | air |  |
| 3 | infinity | -0.15309 | air | stop |
| 4 | 5.36805 | 1.129431 | 1.607 / 26.6 | element 2, asphere |
| 5 | 2.7974 | 0.124765 | air | asphere |
| 6 | 3.43634 | 1.804387 | 1.565 / 58 | element 3, asphere |
| 7 | -7.28982 | 1.206457 | air | asphere |
| 8 | 3.65813 | 1.737963 | 1.565 / 58 | element 4, asphere |
| 9 | -6.80087 | 0.312396 | air | asphere |
| 10 | -5.89778 | 0.613885 | 1.65 / 21.4 | element 5, asphere |
| 11 | 4.2614 | 0.7 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 1.250999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0.698409 | -1.03074E-02 | -1.02374E-03 | 4.42233E-05 | -1.93844E-05 | 7.43486E-07 | -5.21505E-12 |
| 5 | -2.996609 | -7.24491E-03 | -2.96856E-04 | 8.08904E-05 | -2.87226E-06 | -1.23955E-07 | 1.64886E-08 |
| 6 | -3.954761 | -4.31867E-03 | 1.78538E-04 | 9.38088E-06 | -1.34457E-06 | 9.08612E-09 | 2.77623E-09 |
| 7 | 0.183807 | -1.39486E-02 | 1.57033E-03 | -1.68263E-04 | 6.73538E-06 | 2.92408E-07 | -4.12652E-08 |
| 8 | -5.185619 | -1.81404E-03 | 3.00621E-04 | 5.42816E-05 | -9.48829E-06 | 2.67535E-07 | 7.22659E-09 |
| 9 | -22.79217 | -3.00968E-03 | 1.62684E-03 | -2.39275E-04 | -6.59457E-05 | 1.30969E-05 | -5.48989E-07 |
| 10 | -11.05268 | 2.06877E-03 | -8.95221E-04 | -4.09098E-04 | 4.0737E-05 | -2.46793E-06 | 5.79423E-07 |
| 11 | 0.760819 | 2.37006E-03 | -2.4248E-03 | 2.56997E-05 | 8.02185E-06 | 6.02923E-06 | -1.11235E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.67006 | mm | 0.0107 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.8106 | mm | 0.0865 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.4705 | mm | 0.0918 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.38754 | mm | 0.0351 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.46521 | mm | 0.0357 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.6862 | mm | 0.0295 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element5` (calculated -3.71751). The patent means something else, or the number was misread.
