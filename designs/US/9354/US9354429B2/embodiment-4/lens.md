# Miniature camera lens, 5 elements, 2.86 mm, f/2.05

- lens: US9354429B2/embodiment-4
- source: US9354429B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.05
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 2.86 mm at f/2.05, with a half field of 37.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.77 | 0.35 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.44 | 0.03 | air | asphere |
| 3 | 1.58 | 0.32 | 1.642 / 22 | element 2, stop, asphere |
| 4 | 0.88 | 0.17 | air | asphere |
| 5 | 3.35 | 0.58 | 1.544 / 55.9 | element 3, asphere |
| 6 | -2.25 | 0.62 | air | asphere |
| 7 | -0.64 | 0.23 | 1.585 / 30 | element 4, asphere |
| 8 | -0.78 | 0.03 | air | asphere |
| 9 | 2.15 | 0.84 | 1.533 / 55.7 | element 5, asphere |
| 10 | 1.55 | 0.2 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.9441 | 1.7469E-02 | -9.3502E-03 | -3.4098E-03 | 4.1752E-02 | -4.7041E-02 | 1.5725E-02 | 0 |
| 2 | -13.794 | -3.5593E-02 | 7.4087E-02 | -1.1143E-01 | 1.4714E-01 | -1.2136E-01 | 4.034E-02 | 1.0717E-04 |
| 3 | -3.7069 | -1.2881E-02 | -6.7375E-02 | -1.6104E-01 | 2.1745E-01 | -1.8461E-01 | 0 | 0 |
| 4 | -6.0381 | 1.5799E-01 | -1.8708E-01 | -1.9624E-01 | 1.9838E-01 | -6.2738E-02 | -8.6854E-02 | 0 |
| 5 | 5.6053 | 1.3455E-02 | 3.1406E-01 | -3.1078E-01 | -2.1621E-01 | 5.1465E-01 | -2.3225E-01 | 0 |
| 6 | -15.552 | -1.4525E-01 | 2.3419E-01 | -2.463E-01 | 2.1064E-01 | 0 | 0 | 0 |
| 7 | -3.5153 | -4.9766E-03 | 7.2248E-02 | -1.6594E-01 | -2.763E-02 | 2.3887E-01 | -2.5965E-01 | 0 |
| 8 | -3.7747 | 1.0171E-02 | 3.7634E-02 | 3.8315E-02 | -4.2937E-03 | -4.8566E-02 | 2.3936E-02 | 0 |
| 9 | 0.29069 | -3.5382E-01 | 2.3004E-01 | -1.6374E-01 | 8.6319E-02 | -2.5658E-02 | 3.1888E-03 | 0 |
| 10 | -13.893 | -2.1859E-02 | -2.8641E-02 | 2.0093E-02 | -7.6998E-03 | 1.485E-03 | -1.1898E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.43 | mm | 0.0274 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.79 | mm | 0.0303 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.57 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.43 | mm | 0.115 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.44 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -15.4841): radii printed to 2 decimals are too coarse
  for this weak element (-14.43 vs -15.48).
