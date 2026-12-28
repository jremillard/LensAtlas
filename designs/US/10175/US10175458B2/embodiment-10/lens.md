# Camera lens, 5 elements, 10.01 mm, f/2.8

- lens: US10175458B2/embodiment-10
- source: US10175458B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.01
- f_number: 2.8
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 10.01 mm at f/2.8, with a half field of 14.5 degrees.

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
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.815 | air | stop |
| 2 | 2.405 | 1.903 | 1.544 / 55.9 | element 1, asphere |
| 3 | 63.407 | 0.392 | air | asphere |
| 4 | -2.187 | 0.45 | 1.66 / 20.4 | element 2, asphere |
| 5 | -6.232 | 0.167 | air | asphere |
| 6 | 8.814 | 0.524 | 1.66 / 20.4 | element 3, asphere |
| 7 | 10.117 | 0.296 | air | asphere |
| 8 | -3.943 | 0.625 | 1.66 / 20.4 | element 4, asphere |
| 9 | -3.113 | 0.385 | air | asphere |
| 10 | -24.8 | 0.402 | 1.544 / 55.9 | element 5, asphere |
| 11 | 15.467 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 3.903 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.32931 | -3.3078E-03 | 3.922E-04 | -5.7668E-04 | 1.6076E-04 | -2.6087E-05 | 0 |
| 3 | -99 | 2.8751E-02 | -7.0779E-03 | -2.5533E-03 | 1.94E-03 | -4.5204E-05 | 0 |
| 4 | -15.28 | 1.1172E-01 | -1.132E-01 | 5.0277E-02 | -8.2251E-03 | -1.0095E-04 | 0 |
| 5 | -45.131 | 3.2805E-01 | -3.8787E-01 | 2.7257E-01 | -1.3186E-01 | 4.8364E-02 | -8.6999E-03 |
| 6 | 31.079 | 6.8893E-02 | -1.8128E-01 | 1.462E-01 | -7.7637E-02 | 3.2177E-02 | -5.9694E-03 |
| 7 | 17.379 | -3.0538E-02 | -2.7964E-02 | 6.4881E-02 | -4.2528E-02 | 1.0035E-02 | 0 |
| 8 | -7.721 | 6.3352E-02 | -1.1809E-01 | 2.0898E-01 | -1.7572E-01 | 6.8465E-02 | -1.0228E-02 |
| 9 | -2.7995 | 3.9864E-02 | -8.7797E-02 | 1.4042E-01 | -1.0773E-01 | 3.8697E-02 | -5.2074E-03 |
| 10 | 89.439 | -1.0075E-01 | -5.025E-02 | 1.1484E-01 | -9.0116E-02 | 3.0823E-02 | -3.7347E-03 |
| 11 | 75.141 | -1.0859E-01 | 2.1072E-02 | 8.5198E-03 | -1.1484E-02 | 4.0352E-03 | -4.9313E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.01 | mm | 0.04 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.55 | mm | 0.0364 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 89.43 | mm | 0.715 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.25 | mm | 0.138 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.46 | mm | 0.14 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
