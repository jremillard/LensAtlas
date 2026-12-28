# Miniature camera lens, 5 elements, 2.7 mm, f/2.1

- lens: US8743479B2/embodiment-9
- source: US8743479B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.7
- f_number: 2.1
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.7 mm at f/2.1, with a
half field of 39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.101 | air | stop |
| 2 | 1.45195 | 0.506 | 1.535 / 56.3 | element 1, asphere |
| 3 | 44.0146 | 0.224 | air | asphere |
| 4 | -8.4572 | 0.22 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.24926 | 0.052 | air | asphere |
| 6 | 3.359 | 0.475 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.34867 | 0.356 | air | asphere |
| 8 | -0.83992 | 0.395 | 1.614 / 25.6 | element 4, asphere |
| 9 | -0.77894 | 0.049 | air | asphere |
| 10 | -18.6916 | 0.795 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.19203 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.208 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.173756 | -3.16663E-02 | 3.00455E-03 | -8.63934E-02 | 1.43901E-01 | -1.10184E+00 | 8.55186E-02 | 0 |
| 3 | -90 | -1.41891E-01 | -3.03651E-01 | 4.83118E-01 | -1.1082E+00 | -3.28611E-02 | -1.22676E-01 | 0 |
| 4 | -2.63103 | -6.23645E-01 | 7.16818E-01 | -1.15318E+00 | 4.09945E-01 | -1.16409E-01 | 7.8495E-02 | 0 |
| 5 | -18.2068 | -3.43763E-01 | 4.03655E-01 | -4.3461E-01 | 4.1094E-02 | -4.60316E-02 | 3.67944E-02 | 0 |
| 6 | 11.5179 | -1.66933E-01 | -2.08559E-01 | 5.28194E-01 | -1.65333E-01 | -1.71689E+00 | 2.9572E+00 | -1.77434E+00 |
| 7 | 0.448898 | 4.54087E-02 | -1.75617E-02 | 5.03578E-02 | 6.90734E-01 | -5.50528E-01 | 1.1565E-03 | 0 |
| 8 | -0.684863 | -7.75668E-02 | -2.23908E-01 | 1.19649E+00 | -1.32342E+00 | 5.07192E-01 | 3.95168E-01 | -4.07617E-01 |
| 9 | -0.570639 | 1.05188E-01 | -1.06409E-02 | 8.82313E-02 | 1.11069E-01 | -6.00196E-02 | -4.71622E-02 | 4.88474E-02 |
| 10 | -20 | -2.39529E-01 | 1.0374E-01 | -4.96521E-02 | 1.21381E-02 | 5.31833E-03 | -4.75049E-04 | -6.22991E-04 |
| 11 | -5.59886 | -9.54901E-02 | 4.41261E-02 | -2.07573E-02 | 5.93182E-03 | -9.41511E-04 | 6.12254E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.78 | mm | 0.0222 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.88 | mm | 0.015 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.04 | mm | 0.0403 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
