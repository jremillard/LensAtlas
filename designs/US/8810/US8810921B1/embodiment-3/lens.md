# Miniature camera lens, 5 elements, 3.45 mm, f/2.05

- lens: US8810921B1/embodiment-3
- source: US8810921B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.45
- f_number: 2.05
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.45 mm at f/2.05, with a half field
of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.186 | air | stop |
| 2 | 1.724 | 0.378 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.743 | 0.092 | air | asphere |
| 4 | 1.515 | 0.377 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.675 | 0.349 | air | asphere |
| 6 | -4.473 | 0.405 | 1.65 / 21.4 | element 3, asphere |
| 7 | 27.97 | 0.156 | air | asphere |
| 8 | -5.362 | 0.747 | 1.535 / 55.7 | element 4, asphere |
| 9 | -0.994 | 0.363 | air | asphere |
| 10 | 2.4 | 0.332 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.855 | 0.8 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.3744 | 1.6007E-01 | 4.076E-04 | -7.4151E-01 | 2.2773E+00 | -3.5597E+00 | 2.8616E+00 | -9.828E-01 |
| 3 | -7.1658 | -7.6615E-02 | -1.6688E-01 | 5.3163E-01 | -1.314E+00 | 1.3554E+00 | -6.0013E-01 | 4.8644E-02 |
| 4 | -3.5348 | -1.0353E-01 | -1.3223E-01 | 3.5962E-01 | -1.279E+00 | 1.3966E+00 | -6.5443E-01 | 1.7377E-01 |
| 5 | -13.963 | -7.4883E-02 | -1.3289E-01 | 5.8826E-02 | -5.6454E-01 | 9.4579E-01 | -5.0657E-01 | 1.0009E-01 |
| 6 | 5 | -2.2792E-01 | -1.7151E-01 | 4.6872E-01 | -1.026E+00 | 1.8931E+00 | -1.518E+00 | 4.3319E-01 |
| 7 | -30 | -1.2805E-01 | 2.04E-01 | -7.5453E-01 | 1.1443E+00 | -7.509E-01 | 2.1057E-01 | -1.4115E-02 |
| 8 | 0.72026 | 6.182E-02 | 4.0378E-01 | -1.2873E+00 | 1.6451E+00 | -1.0807E+00 | 3.5886E-01 | -4.7639E-02 |
| 9 | -3.5375 | -7.4368E-02 | 1.5592E-01 | -1.0484E-01 | 1.5269E-02 | 2.8393E-02 | -1.7116E-02 | 2.8492E-03 |
| 10 | -0.29236 | -2.1542E-01 | 8.0204E-02 | -2.7439E-02 | 7.9186E-03 | -1.6123E-03 | 2.1098E-04 | -1.4392E-05 |
| 11 | -3.8262 | -1.3262E-01 | 6.373E-02 | -2.4279E-02 | 6.0373E-03 | -9.6057E-04 | 8.8184E-05 | -3.5305E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.0138 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 36.23 | mm | 0.29 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.95 | mm | 0.0316 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.91 | mm | 0.0473 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.15 | mm | 0.0172 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.69 | mm | 0.0215 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
