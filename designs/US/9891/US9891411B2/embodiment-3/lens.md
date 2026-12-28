# Wide-angle lens, 5 elements, 3.314 mm, f/1.7

- lens: US9891411B2/embodiment-3
- source: US9891411B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.314
- f_number: 1.7
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.314 mm at
f/1.7, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 2.631731507 | 0.546 | 1.515 / 56.55 | element 1, asphere |
| 3 | 9.41378194 | 0 | air | asphere |
| 4 | infinity | 0.235 | air |  |
| 5 | 3.954634241 | 0.2 | 1.642 / 22.46 | element 2, asphere |
| 6 | 2.526711134 | 0.115 | air | asphere |
| 7 | 7.306484962 | 0.402 | 1.545 / 55.96 | element 3, asphere |
| 8 | -19.12523283 | 0.474 | air | asphere |
| 9 | -2.92450708 | 0.636 | 1.545 / 55.96 | element 4, asphere |
| 10 | -0.857664569 | 0.1 | air | asphere |
| 11 | 2.717930148 | 0.5 | 1.545 / 55.96 | element 5, asphere |
| 12 | 0.816810393 | 0.676 | air | asphere |
| 13 | infinity | 0.42 | 1.517 / 23.89 |  |
| 14 | infinity | 0.647 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -12.73623 | 8.989139E-02 | -1.685746E-01 | 2.067949E-01 | -2.656517E-02 | -4.156695E-01 | 5.310049E-01 | -2.158551E-01 |
| 3 | -89.94571 | -8.801787E-02 | 1.635415E-02 | -9.136509E-02 | 9.646675E-03 | 1.082133E-01 | -1.09454E-01 | 2.8468E-02 |
| 5 | -89.99827 | -5.326987E-02 | -1.648141E-01 | -2.914127E-01 | 9.517212E-01 | -1.090863E+00 | 6.084599E-01 | -1.43514E-01 |
| 6 | -33.99433 | -5.112677E-02 | 2.679107E-01 | -1.032026E+00 | 1.686469E+00 | -1.413579E+00 | 5.891591E-01 | -9.801667E-02 |
| 7 | -13.8506 | -2.65145E-01 | 7.865662E-01 | -1.385025E+00 | 1.545862E+00 | -1.047634E+00 | 3.862245E-01 | -5.868262E-02 |
| 8 | -90 | -2.132429E-01 | 3.665884E-01 | -5.799663E-01 | 6.637889E-01 | -4.761364E-01 | 1.88614E-01 | -3.048199E-02 |
| 9 | 0.8398264 | -2.294133E-01 | 4.082066E-01 | -6.314968E-01 | 6.45045E-01 | -3.632296E-01 | 1.074678E-01 | -1.332057E-02 |
| 10 | -1.96505 | -2.604434E-02 | -1.996553E-02 | 2.531427E-02 | -7.32426E-02 | 8.400426E-02 | -3.363325E-02 | 4.46864E-03 |
| 11 | -89.99948 | 9.161303E-02 | -1.102602E-01 | 5.756599E-02 | -1.796686E-02 | 3.201352E-03 | -2.959279E-04 | 1.101537E-05 |
| 12 | -5.01402 | -1.294124E-02 | -7.145686E-03 | 3.991763E-03 | -1.021783E-03 | 1.335029E-04 | -8.605652E-06 | 2.103133E-07 |

| surface | A18 |
|---|---|
| 2 | 5.170214E-05 |
| 3 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3138 | mm | 0.0133 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.887 | mm | 0.0551 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.435 | mm | 0.0915 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.73 | mm | 0.0778 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.004 | mm | 0.016 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.357 | mm | 0.0189 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -11.5314): patent's element focal length is at the 555
  nm reference; the printed index 1.642 is the d-line value.
