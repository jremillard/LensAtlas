# Miniature camera lens, 4 elements, 7.63 mm, f/2.71

- lens: US10306031B2/embodiment-7
- source: US10306031B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.63
- f_number: 2.71
- half_field_deg: 19.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
assembly, imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 7.63 mm at f/2.71, with a half field of 19.3 degrees.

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
- Half field: 19.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.6 | 1.517 / 64.2 |  |
| 2 | infinity | 0.5 | air |  |
| 3 | infinity | -0.419 | air | stop |
| 4 | 2.238 | 1.799 | 1.545 / 56 | element 1, asphere |
| 5 | -3.722 | 0.13 | air | asphere |
| 6 | -1.857 | 0.464 | 1.584 / 28.2 | element 2, asphere |
| 7 | -19.321 | 0.741 | air | asphere |
| 8 | -6.277 | 0.823 | 1.614 / 26 | element 3, asphere |
| 9 | -1.786 | 0.141 | air | asphere |
| 10 | -0.972 | 0.485 | 1.582 / 30.2 | element 4, asphere |
| 11 | -2.027 | 1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 2.081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.46728 | -9.5886E-04 | 1.8292E-03 | -4.6778E-03 | 2.5079E-03 | -7.7716E-04 | 0 | 0 |
| 5 | 4.174 | 2.7697E-02 | -1.7606E-02 | -5.0907E-03 | 1.0979E-02 | -4.6423E-03 | 7.2472E-04 | 0 |
| 6 | -1.4607 | 1.9909E-01 | -1.6882E-01 | 1.054E-01 | -4.7155E-02 | 1.4407E-02 | -2.0556E-03 | 0 |
| 7 | -17.12 | 1.8355E-01 | -9.7242E-02 | 2.0412E-02 | 3.9669E-02 | -3.9811E-02 | 1.2002E-02 | 0 |
| 8 | -44.624 | -7.9442E-02 | -6.1898E-03 | -6.6453E-02 | 6.7891E-02 | -5.3758E-02 | 1.47E-02 | 0 |
| 9 | 0.56214 | -2.8021E-02 | 5.1645E-02 | -5.5644E-02 | 6.3185E-02 | -3.1204E-02 | 7.1824E-03 | 0 |
| 10 | -0.64173 | 1.462E-01 | 5.0804E-02 | -1.0706E-01 | 1.1735E-01 | -6.1115E-02 | 1.7421E-02 | -2.2411E-03 |
| 11 | 0.044882 | 9.9504E-02 | 1.0346E-03 | -4.01E-02 | 3.3687E-02 | -1.5074E-02 | 3.7289E-03 | -3.8893E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.63 | mm | 0.0305 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.55 | mm | 0.0284 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.86 | mm | 0.0309 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
