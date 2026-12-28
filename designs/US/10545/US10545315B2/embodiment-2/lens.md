# Miniature camera lens, 5 elements, 8.64 mm, f/2.4

- lens: US10545315B2/embodiment-2
- source: US10545315B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.64
- f_number: 2.4
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.64 mm at f/2.4, with a half field of 16 degrees.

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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.877 | air | stop |
| 2 | 2.287 | 1.3 | 1.545 / 56 | element 1, asphere |
| 3 | -9.458 | 0.184 | air | asphere |
| 4 | -4.406 | 0.608 | 1.614 / 26 | element 2, asphere |
| 5 | 6.613 | 0.583 | air | asphere |
| 6 | -19.608 | 1.147 | 1.66 / 20.4 | element 3, asphere |
| 7 | -2.649 | 0.322 | air | asphere |
| 8 | -1.571 | 0.35 | 1.66 / 20.4 | element 4, asphere |
| 9 | -2.334 | 0.661 | air | asphere |
| 10 | -2.629 | 0.416 | 1.584 / 28.2 | element 5, asphere |
| 11 | -6.76 | 1.41 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 1.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11864 | -1.3043E-03 | 3.7119E-05 | 5.4734E-05 | -1.4204E-04 | 7.647E-05 | -1.419E-05 | 0 |
| 3 | -28.283 | 1.8347E-02 | -1.0917E-02 | 5.6941E-03 | -1.2594E-03 | -6.0769E-05 | 4.4367E-05 | 0 |
| 4 | 4.3618 | 5.8974E-02 | -2.8925E-02 | 1.5658E-02 | -4.1953E-03 | 3.2054E-04 | 5.9197E-05 | 0 |
| 5 | -15.721 | 4.412E-02 | -2.3382E-02 | 8.5472E-03 | 2.1054E-03 | -2.5206E-03 | 4.5843E-04 | 0 |
| 6 | 82.431 | -3.2486E-02 | -1.3734E-02 | -4.6701E-03 | 5.7307E-03 | -2.465E-03 | 6.4276E-05 | 0 |
| 7 | -11.31 | -3.8938E-02 | -1.3054E-02 | 1.9843E-02 | -1.0895E-02 | 2.9641E-03 | -3.2953E-04 | 0 |
| 8 | -10.146 | 5.2709E-02 | 9.9933E-03 | -5.2207E-02 | 6.3131E-02 | -3.5972E-02 | 1.0303E-02 | -1.2101E-03 |
| 9 | -18.629 | 8.3166E-02 | -4.333E-03 | -6.8813E-02 | 9.3478E-02 | -5.841E-02 | 1.8853E-02 | -2.4621E-03 |
| 10 | 0.89187 | 4.9502E-02 | -8.3356E-02 | 6.2984E-02 | -3.1019E-02 | 1.0223E-02 | -1.7347E-03 | 1.4443E-04 |
| 11 | 5.2134 | 1.0817E-02 | -3.3438E-02 | 2.4194E-02 | -1.0452E-02 | 2.7873E-03 | -3.8778E-04 | 1.7882E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.64 | mm | 0.0346 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.52 | mm | 0.0282 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.22 | mm | 0.0338 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.91 | mm | 0.0713 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.65 | mm | 0.0612 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
