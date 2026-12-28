# Miniature camera lens, 5 elements, 2.95 mm, f/1.8

- lens: US9182573B1/embodiment-9
- source: US9182573B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 1.8
- half_field_deg: 44.51
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Imaging lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 2.95 mm at f/1.8, with a half field of 44.51 degrees.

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
- Half field: 44.51 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.037 | 0.4 | 1.544 / 55.9 | element 1, stop, asphere |
| 2 | 5.334 | 0.22 | air | asphere |
| 3 | 2.767 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 4 | 2.06 | 0.16 | air | asphere |
| 5 | 31.855 | 0.7 | 1.533 / 55.7 | element 3, asphere |
| 6 | -1.771 | 0.44 | air | asphere |
| 7 | -0.526 | 0.24 | 1.65 / 21.4 | element 4, asphere |
| 8 | -0.817 | 0.03 | air | asphere |
| 9 | 0.92 | 0.76 | 1.544 / 55.9 | element 5, asphere |
| 10 | 1.147 | 0.46 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.5419 | 4.0202E-02 | -3.68E-02 | 1.5613E-01 | -5.0707E-01 | 6.746E-01 | -3.7589E-01 | 0 |
| 2 | -60.182 | -4.8689E-02 | -1.9251E-02 | -3.3044E-02 | -9.7264E-03 | -4.3337E-02 | 5.5646E-02 | -6.3037E-02 |
| 3 | -2.0842 | -2.8524E-01 | 4.5101E-02 | -2.7611E-03 | -3.275E-01 | 5.3572E-01 | -3.5586E-01 | 0 |
| 4 | 2.09 | -2.7711E-01 | 5.8464E-02 | -1.0321E-01 | 6.7385E-02 | -4.7758E-02 | 5.7583E-03 | 0 |
| 5 | -16.95 | -6.5856E-02 | -3.8264E-02 | 6.7828E-03 | -9.9494E-02 | 1.3538E-01 | -3.7764E-02 | 0 |
| 6 | 0.26936 | -8.8641E-02 | 4.9665E-02 | -1.8866E-01 | 2.9051E-01 | -1.9191E-01 | 5.1541E-02 | 0 |
| 7 | -3.3791 | -2.523E-01 | 3.9259E-02 | 1.4824E-01 | 3.8491E-02 | -1.3558E-01 | 4.1699E-02 | 0 |
| 8 | -3.1864 | -1.281E-01 | -2.3884E-02 | 1.2446E-01 | -1.6655E-02 | -4.0954E-02 | 1.4253E-02 | 0 |
| 9 | -6.3322 | -4.4426E-02 | -2.0798E-02 | 2.307E-03 | 5.1414E-03 | -2.433E-03 | 3.2518E-04 | 0 |
| 10 | -3.8045 | -3.725E-02 | -2.7155E-03 | 3.4966E-03 | -9.5975E-04 | 1.0716E-04 | -4.6907E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.811 | mm | 0.0465 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.143 | mm | 0.113 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.167 | mm | 0.0253 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.359 | mm | 0.0269 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.906 | mm | 0.0312 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
