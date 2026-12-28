# Miniature camera lens, 5 elements, 4.209 mm, f/1.6

- lens: US9798111B2/embodiment-5
- source: US9798111B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.209
- f_number: 1.6
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.209 mm at
f/1.6, with a half field of 41 degrees.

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
- Half field: 41.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.54109 | air | stop |
| 2 | 1.94778 | 0.646688 | 1.565 / 58 | element 1, asphere |
| 3 | 6.03771 | 0.808171 | air | asphere |
| 4 | -4.39423 | 0.296636 | 1.65 / 21.4 | element 2, asphere |
| 5 | -5.53463 | 0.108087 | air | asphere |
| 6 | -7.53982 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | -6.13186 | 0.093294 | air | asphere |
| 8 | -3.80138 | 1.17407 | 1.565 / 58 | element 4, asphere |
| 9 | -1.1079 | 0.05 | air | asphere |
| 10 | 8.14431 | 0.630687 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.14728 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.952368 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.747515 | 2.47064E-02 | 2.63578E-02 | -2.14518E-02 | 5.29933E-03 | 4.40566E-03 | -1.95481E-03 |
| 3 | 12.497346 | -9.23431E-05 | -5.1614E-03 | 2.86506E-03 | -3.33368E-03 | 2.80284E-03 | -1.36893E-03 |
| 4 | 6.846206 | -6.55236E-02 | 5.68629E-03 | 1.01153E-02 | 1.54374E-03 | -8.84763E-03 | 3.05936E-03 |
| 5 | 10.112645 | -5.10135E-02 | -4.25165E-04 | 2.02521E-02 | -2.58657E-03 | -6.95606E-03 | 1.23844E-03 |
| 6 | 32.701259 | -2.71571E-02 | -1.7275E-02 | -7.56357E-03 | 4.58729E-03 | 6.12851E-03 | -4.10701E-03 |
| 7 | 14.397738 | -6.43261E-03 | -1.19084E-02 | 3.83696E-04 | 4.87453E-04 | 2.34424E-03 | -4.3217E-04 |
| 8 | -4.35146 | 6.85033E-03 | 8.64035E-03 | -1.2047E-03 | -4.42725E-05 | 1.36688E-05 | -9.47643E-06 |
| 9 | -4.039633 | -3.44124E-02 | 7.21975E-03 | 7.67209E-04 | 1.0428E-04 | -4.74733E-05 | -3.16518E-06 |
| 10 | -36.35709 | -4.64977E-02 | 4.81182E-03 | -1.08376E-04 | 6.29657E-06 | 1.11587E-05 | -1.96697E-06 |
| 11 | -6.835411 | -3.17529E-02 | 5.00275E-03 | -5.51816E-04 | -1.70537E-05 | 8.26503E-06 | -4.8446E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.20882 | mm | 0.0168 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.79873 | mm | 0.0384 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -36.2728 | mm | 0.29 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 47.431 | mm | 0.379 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.38301 | mm | 0.0191 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.35543 | mm | 0.0188 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 47.8413): weak element; table gives 47.84, printed
  47.431, within index/radius precision.
