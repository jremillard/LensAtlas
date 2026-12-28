# Miniature camera lens, 5 elements, 5.29 mm, f/2.65

- lens: US10437017B2/embodiment-10
- source: US10437017B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.29
- f_number: 2.65
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 5.29 mm at f/2.65, with a half field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.431 | air | stop |
| 2 | 1.388 | 0.683 | 1.507 / 70.5 | element 1, asphere |
| 3 | 12.273 | 0.244 | air | asphere |
| 4 | -6.844 | 0.238 | 1.584 / 28.2 | element 2, asphere |
| 5 | 4.897 | 0.232 | air | asphere |
| 6 | infinity | 0.08 | air |  |
| 7 | 91.466 | 0.319 | 1.614 / 26 | element 3, asphere |
| 8 | -18.44 | 0.916 | air | asphere |
| 9 | 2.457 | 0.371 | 1.511 / 56.8 | element 4, asphere |
| 10 | 1.468 | 0.33 | air | asphere |
| 11 | 4.119 | 0.59 | 1.614 / 26 | element 5, asphere |
| 12 | 5.05 | 0.3 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.684 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.62732 | 2.84E-02 | 1.6984E-02 | 9.9928E-03 | -8.3833E-03 | 9.7395E-03 | 0 | 0 |
| 3 | 11.702 | -1.9599E-02 | 1.0958E-01 | -1.8561E-01 | 1.782E-01 | -7.4395E-02 | 0 | 0 |
| 4 | -19.845 | -1.7953E-02 | 2.8851E-01 | -5.2021E-01 | 4.5124E-01 | -1.8233E-01 | 0 | 0 |
| 5 | -50.184 | 2.7603E-02 | 4.3322E-01 | -1.0723E+00 | 2.0484E+00 | -2.1636E+00 | 9.5747E-01 | 0 |
| 7 | 90 | -2.0629E-01 | 2.7685E-01 | -3.1011E-01 | 5.2585E-01 | -4.7872E-01 | 1.4821E-01 | 0 |
| 8 | 45.81 | -1.5789E-01 | 2.3261E-01 | -2.8E-01 | 4.0337E-01 | -2.8137E-01 | 6.7885E-02 | 0 |
| 9 | -0.76297 | -2.7473E-01 | 1.192E-01 | -9.5741E-02 | 6.7633E-02 | -2.5454E-02 | 4.8479E-03 | -3.7427E-04 |
| 10 | -5.3306 | -1.1533E-01 | 2.0163E-02 | 1.9808E-03 | -4.7167E-03 | 2.4093E-03 | -5.4878E-04 | 4.5581E-05 |
| 11 | -14.964 | -7.4093E-02 | 3.8053E-02 | -1.2789E-02 | 2.46E-03 | -1.9785E-04 | -5.6359E-06 | 1.1462E-06 |
| 12 | -20.762 | -7.0136E-02 | 1.8906E-02 | 2.3052E-03 | -2.8176E-03 | 7.1939E-04 | -8.083E-05 | 3.4333E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.29 | mm | 0.0212 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.85 | mm | 0.0388 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 25.03 | mm | 0.2 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.17 | mm | 0.0654 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 29.34 | mm | 0.235 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
