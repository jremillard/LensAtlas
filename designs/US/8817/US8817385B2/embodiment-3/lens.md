# Miniature camera lens, 5 elements, 3.3 mm, f/2.35

- lens: US8817385B2/embodiment-3
- source: US8817385B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.35
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.3 mm at f/2.35, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.174 | air | stop |
| 2 | 1.339 | 0.573 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.23 | 0.193 | air | asphere |
| 4 | -30.769 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.265 | 0.082 | air | asphere |
| 6 | 12.471 | 0.488 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.24 | 0.163 | air | asphere |
| 8 | -0.781 | 0.26 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.917 | 0.16 | air | asphere |
| 10 | -4.537 | 0.985 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.944 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0881 | -8.481E-02 | 2.375E-01 | -1.1289E+00 | 1.6792E+00 | -5.0563E-01 | -1.114E+00 | 0 |
| 3 | -30 | -9.0064E-02 | -3.0391E-03 | -5.141E-02 | -4.2111E-01 | -3.1042E-01 | 1.8819E-01 | 0 |
| 4 | -1 | -4.5195E-01 | 3.5623E-01 | -4.3621E-01 | -4.825E-01 | -5.3289E-01 | 6.8644E-01 | 0 |
| 5 | -23.635 | -4.0308E-01 | 5.4841E-01 | -4.1073E-01 | -1.1316E-01 | -1.5801E-02 | -6.5271E-02 | 0 |
| 6 | 3 | -2.1844E-01 | 6.7512E-02 | 6.0942E-01 | -3.7456E-01 | -1.7093E+00 | 2.907E+00 | -1.7735E+00 |
| 7 | 0.13722 | 1.4777E-01 | 3.1618E-03 | -4.2953E-02 | 2.7273E-01 | -4.4932E-01 | 9.1706E-02 | 6.8558E-02 |
| 8 | -1.9632 | 2.9873E-01 | -4.5005E-01 | 7.84E-01 | -9.5897E-01 | 1.8208E-01 | 3.2422E-01 | -4.8794E-01 |
| 9 | -0.97034 | 2.9109E-01 | -2.288E-01 | 2.3054E-01 | 7.465E-02 | -1.9347E-01 | -1.5166E-01 | 1.6081E-01 |
| 10 | -12.941 | -3.3396E-01 | 1.0374E-01 | -2.4117E-02 | -1.8644E-02 | 1.6144E-02 | -5.4966E-03 | -2.7688E-02 |
| 11 | -10.654 | -1.0505E-01 | 5.3242E-02 | -2.417E-02 | 6.3352E-03 | -9.1865E-04 | 2.6827E-05 | 5.9862E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.53 | mm | 0.0362 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.14 | mm | 0.0171 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -32.76 | mm | 0.262 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.42 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
