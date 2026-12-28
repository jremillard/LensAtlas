# Camera lens, 4 elements, 10.09 mm, f/2.8

- lens: US10139594B2/embodiment-7
- source: US10139594B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.09
- f_number: 2.8
- half_field_deg: 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 10.09 mm at f/2.8, with a half field of 14.9 degrees.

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
- Half field: 14.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.695 | air | stop |
| 2 | 2.594 | 1.531 | 1.544 / 56 | element 1, asphere |
| 3 | -70.682 | 0.229 | air | asphere |
| 4 | -5.73 | 1.728 | 1.607 / 26.6 | element 2, asphere |
| 5 | 16.486 | 0.542 | air | asphere |
| 6 | -12.97 | 1.204 | 1.66 / 20.4 | element 3, asphere |
| 7 | -5.628 | 0.433 | air | asphere |
| 8 | -3.055 | 0.43 | 1.634 / 23.8 | element 4, asphere |
| 9 | -6.13 | 0.595 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 3.163 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.16798 | -3.4096E-03 | 1.1663E-03 | -2.0145E-03 | 1.1707E-03 | -4.4302E-04 | 1.0777E-04 | -1.1676E-05 |
| 3 | -89.745 | -5.6502E-03 | -7.6076E-04 | -4.6823E-04 | 1.6065E-03 | 5.7443E-04 | -1.907E-04 | 0 |
| 4 | 8.9938 | 1.238E-02 | -1.3443E-03 | 3.1465E-03 | 1.8021E-03 | -4.2952E-04 | 1.9949E-05 | 0 |
| 5 | 87.695 | -5.0516E-03 | 2.9221E-03 | 9.5752E-04 | -2.4377E-04 | 3.5021E-04 | 0 | 0 |
| 6 | -90.005 | -6.501E-02 | 5.2741E-04 | -1.6566E-02 | 1.5517E-02 | -7.108E-03 | 1.3753E-03 | 0 |
| 7 | -5.6432 | -3.3529E-02 | 7.7618E-03 | -6.328E-04 | 2.4406E-04 | -1.5516E-04 | 2.4113E-05 | 0 |
| 8 | -0.46108 | 3.5288E-02 | 1.9292E-02 | -9.1022E-03 | 1.9283E-03 | -2.3994E-04 | 1.7487E-05 | -5.7635E-07 |
| 9 | -2.7457 | 2.8294E-02 | 7.9456E-03 | -5.3639E-03 | 1.5306E-03 | -2.5427E-04 | 2.3228E-05 | -8.8194E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.09 | mm | 0.0404 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.63 | mm | 0.037 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.8 | mm | 0.0544 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.14 | mm | 0.113 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.16 | mm | 0.0813 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
