# Miniature camera lens, 3 elements, 8.21 mm, f/1.6

- lens: US10859799B2/embodiment-4
- source: US10859799B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.21
- f_number: 1.6
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 8.21 mm at
f/1.6, with a half field of 20 degrees.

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
- Half field: 20.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.62 | air | stop |
| 2 | 5.049001223 | 1.5 | 1.544 / 55.96 | element 1, asphere |
| 3 | 21.85190892 | 3.47 | air | asphere |
| 4 | -2.971036101 | 0.691 | 1.515 / 56.55 | element 2, asphere |
| 5 | -4.009141336 | 0.025 | air | asphere |
| 6 | 2.502801016 | 2.004 | 1.544 / 55.96 | element 3, asphere |
| 7 | 2.778306184 | 1.802 | air | asphere |
| 8 | infinity | 0.5 | 1.517 / 64.13 |  |
| 9 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5585149 | -1.549583E-04 | 6.70244E-05 | -9.257315E-05 | 2.867918E-05 | -5.355978E-06 | 5.019001E-07 | -1.968449E-08 |
| 3 | 0.000000002143368 | 2.542572E-04 | -1.839206E-04 | 1.993386E-05 | -7.396902E-06 | 7.914769E-07 | -4.268271E-08 | 2.73578E-10 |
| 4 | 0 | 7.460809E-02 | -2.733871E-02 | 9.120115E-03 | -2.006444E-03 | 2.787009E-04 | -2.182783E-05 | 7.36231E-07 |
| 5 | 0.0000002883361 | 3.293348E-02 | -1.457881E-02 | 5.880465E-03 | -1.438779E-03 | 2.141868E-04 | -1.763631E-05 | 6.077748E-07 |
| 6 | -0.2551642 | -3.304816E-02 | 2.540543E-03 | -1.748594E-05 | -8.58558E-05 | 9.921635E-06 | 2.643343E-08 | -6.052445E-08 |
| 7 | -2.52452 | -4.835639E-03 | -7.236738E-04 | 2.66379E-04 | -5.847938E-05 | 7.343441E-06 | -5.466306E-07 | 1.837587E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.20998 | mm | 0.0328 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.663 | mm | 0.0933 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -28.743 | mm | 0.23 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.96 | mm | 0.104 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
