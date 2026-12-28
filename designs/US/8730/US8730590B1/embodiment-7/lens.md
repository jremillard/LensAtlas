# Miniature camera lens, 4 elements, 2.22 mm, f/1.85

- lens: US8730590B1/embodiment-7
- source: US8730590B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.22
- f_number: 1.85
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.22 mm at f/1.85, with a half field
of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.286 | 0.835 | 1.572 / 58 | element 1, asphere |
| 2 | 1.919 | 0.151 | air | asphere |
| 3 | infinity | 0.102 | air | stop |
| 4 | -8.807 | 0.43 | 1.572 / 58 | element 2, asphere |
| 5 | -2.6 | 0.219 | air | asphere |
| 6 | -0.987 | 0.529 | 1.572 / 58 | element 3, asphere |
| 7 | -0.884 | 0.04 | air | asphere |
| 8 | 1.015 | 0.48 | 1.572 / 58 | element 4, asphere |
| 9 | 0.88 | 0.5 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.215 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.2159 | 1.546E-01 | 2.4853E-02 | 4.3766E-02 | -3.8498E-02 | 6.9196E-02 | 0 | 0 |
| 2 | -1.5106 | 1.6811E-01 | -3.837E-01 | 3.4914E+00 | -1.3427E+01 | 1.4932E+01 | 0 | 0 |
| 4 | 0.034244 | -3.3353E-01 | 3.3279E-01 | -5.5942E+00 | 2.0147E+01 | -5.1387E+01 | 0 | 0 |
| 5 | 1.2634 | -1.1122E-01 | -1.0588E+00 | 2.2756E+00 | -2.8638E+00 | 6.3416E-01 | 0 | 0 |
| 6 | -9.5251 | -6.1581E-01 | 1.6008E-02 | -2.2186E+00 | 7.2778E+00 | -4.7939E+00 | 0 | 0 |
| 7 | -0.31427 | -4.1948E-02 | -2.4578E-01 | 4.6557E-01 | -4.7561E-01 | 4.6283E-01 | 0 | 0 |
| 8 | -6.4536 | 1.1674E-01 | -9.4993E-01 | 1.7803E+00 | -1.7186E+00 | 9.3187E-01 | -2.7074E-01 | 3.2684E-02 |
| 9 | -0.86283 | -4.7014E-01 | 9.2556E-02 | 1.9004E-01 | -2.1806E-01 | 1.0373E-01 | -2.4516E-02 | 2.3282E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.22 | mm | 0.00888 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.29 | mm | 0.0503 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.15 | mm | 0.0412 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 39.31 | mm | 0.314 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
