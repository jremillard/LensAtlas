# Camera lens, 5 elements, 10.01 mm, f/2.05

- lens: US11860447B2/embodiment-11
- source: US11860447B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.01
- f_number: 2.05
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
10.01 mm at f/2.05, with a half field of 14 degrees.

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
- Half field: 14.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.233 | air | stop |
| 2 | 2.742 | 2.177 | 1.545 / 56.1 | element 1, asphere |
| 3 | -8.454 | 0.081 | air | asphere |
| 4 | 6.428 | 0.325 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.251 | 2.71 | air | asphere |
| 6 | 100 | 0.335 | 1.544 / 56 | element 3, asphere |
| 7 | 3.192 | -0.1 | air | asphere |
| 8 | infinity | 0.533 | air |  |
| 9 | -38.562 | 0.385 | 1.686 / 18.4 | element 4, asphere |
| 10 | -10.353 | 0.554 | air | asphere |
| 11 | -6.544 | 0.867 | 1.686 / 18.4 | element 5, asphere |
| 12 | -4.986 | 0.462 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.33407 | 1.5038E-03 | 1.7118E-04 | -2.9774E-04 | 1.8596E-04 | -5.5815E-05 | 8.3883E-06 | -5.5472E-07 |
| 3 | 0 | -1.69E-02 | 2.1152E-02 | -1.0271E-02 | 2.8565E-03 | -4.6992E-04 | 4.1948E-05 | -1.5726E-06 |
| 4 | 0 | -1.0682E-01 | 6.3344E-02 | -1.7224E-02 | -1.2209E-03 | 2.5024E-03 | -7.8115E-04 | 1.0837E-04 |
| 5 | -13.133 | 2.829E-02 | -5.8219E-02 | 7.829E-02 | -5.4822E-02 | 2.206E-02 | -4.7505E-03 | 4.2947E-04 |
| 6 | 0 | -1.4612E-01 | -2.9212E-02 | 1.2786E-01 | -1.49E-01 | 8.8353E-02 | -2.6064E-02 | 3.0544E-03 |
| 7 | -4.9052 | -9.2295E-02 | -1.1457E-01 | 2.824E-01 | -3.0723E-01 | 1.8518E-01 | -6.417E-02 | 1.2029E-02 |
| 9 | 0 | 3.4977E-02 | -1.5835E-01 | 9.3504E-02 | 1.1812E-01 | -2.4043E-01 | 1.7626E-01 | -6.9074E-02 |
| 10 | 0 | 3.4727E-02 | -1.4132E-01 | 8.8863E-02 | 6.761E-02 | -1.3984E-01 | 9.5851E-02 | -3.5733E-02 |
| 11 | 0 | 2.4611E-02 | -6.0725E-02 | 3.0701E-02 | 1.9841E-02 | -3.1527E-02 | 1.7611E-02 | -5.5953E-03 |
| 12 | -8.0187 | -8.3579E-03 | -1.2688E-02 | 1.6572E-03 | 6.0838E-03 | -4.4759E-03 | 1.5138E-03 | -2.9216E-04 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | 2.9901E-09 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | -5.8104E-06 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | -9.3972E-04 | 0 | 0 | 0 |
| 9 | 1.4495E-02 | -1.2749E-03 | 0 | 0 |
| 10 | 7.7121E-03 | -9.0241E-04 | 4.4031E-05 | 0 |
| 11 | 1.0997E-03 | -1.3268E-04 | 9.0315E-06 | -2.6618E-07 |
| 12 | 3.2879E-05 | -1.9953E-06 | 5.0087E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.01 | mm | 0.04 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.08 | mm | 0.0326 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.59 | mm | 0.0447 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.07 | mm | 0.0486 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.52 | mm | 0.164 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 24.89 | mm | 0.199 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
