# Miniature camera lens, 6 elements, 4.561 mm, f/1.8

- lens: US9599792B2/embodiment-3
- source: US9599792B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.561
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.561 mm at
f/1.8, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0686 | air | stop |
| 2 | 3.4865 | 0.4361 | 1.565 / 58 | element 1, asphere |
| 3 | 17.2377 | 0.3521 | air | asphere |
| 4 | -50.9627 | 0.6286 | 1.565 / 58 | element 2, asphere |
| 5 | -3.0276 | 0.05 | air | asphere |
| 6 | 6.0954 | 0.2356 | 1.65 / 21.4 | element 3, asphere |
| 7 | 6.6237 | 0.05 | air | asphere |
| 8 | 4.0832 | 0.23 | 1.65 / 21.4 | element 4, asphere |
| 9 | 1.8448 | 0.4428 | air | asphere |
| 10 | -24.1872 | 1.2019 | 1.583 / 30.2 | element 5, asphere |
| 11 | -2.1739 | 0.9985 | air | asphere |
| 12 | -2.6099 | 0.5638 | 1.583 / 30.2 | element 6, asphere |
| 13 | 5.1905 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1959 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -9.26219 | -1.00491E-02 | -1.89196E-02 | -6.60783E-03 | 2.66137E-03 | 0 | 0 |
| 3 | -50 | -4.12822E-02 | -1.90263E-02 | 7.34859E-03 | -8.2076E-04 | 0 | 0 |
| 4 | 50 | 1.13503E-02 | -9.05087E-03 | 1.56863E-02 | -4.17823E-03 | 0 | 0 |
| 5 | 1.420274 | 2.20076E-02 | 3.63347E-04 | 1.37146E-04 | -3.81348E-05 | 0 | 0 |
| 6 | -50 | -7.23063E-02 | -1.70081E-02 | 7.93275E-03 | 4.8096E-04 | 0 | 0 |
| 7 | -14.945968 | -6.01176E-02 | -9.38672E-03 | 4.70441E-03 | -2.27539E-04 | 0 | 0 |
| 8 | -50 | -6.41376E-03 | -1.02221E-03 | -5.18485E-03 | 4.80884E-04 | -5.9872E-06 | 2.39906E-06 |
| 9 | -7.791226 | 8.2709E-03 | -8.13405E-04 | -2.09856E-03 | 6.12072E-04 | -6.23353E-05 | 2.14143E-05 |
| 10 | -50 | 1.45944E-02 | 3.35809E-03 | -7.94148E-04 | 9.26689E-05 | 1.72413E-04 | -5.17596E-05 |
| 11 | -3.230262 | -1.0042E-02 | 1.59572E-03 | 1.18935E-03 | -2.35518E-04 | 0 | 0 |
| 12 | 0.697209 | -2.51618E-02 | 1.24433E-02 | -4.64377E-03 | 5.45735E-04 | 1.13893E-06 | -7.24199E-08 |
| 13 | -50 | -1.82176E-02 | 1.91063E-03 | -2.2352E-04 | -3.87303E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5605 | mm | 0.0182 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.6478 | mm | 0.0612 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.6702 | mm | 0.0454 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 99.999 | mm | 0.8 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.3954 | mm | 0.0432 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.0163 | mm | 0.0321 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.9016 | mm | 0.0232 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
