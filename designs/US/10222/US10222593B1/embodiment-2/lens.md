# Miniature camera lens, 6 elements, 3.801 mm, f/2.2

- lens: US10222593B1/embodiment-2
- source: US10222593B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.801
- f_number: 2.2
- half_field_deg: 38.02
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.801 mm at f/2.2, with a half field of
38.02 degrees.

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
- Half field: 38.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.581 | 0.23 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.553 | 0.057 | air | 2 in the patent, asphere |
| 4 | 1.066 | 0.3 | 1.5935 / 67 | 3 in the patent, element 2, asphere |
| 5 | 1.858 | 0.257 | air | 4 in the patent, asphere |
| 6 | 2.81 | 0.23 | 1.8467 / 23.78 | 5 in the patent, element 3, asphere |
| 7 | 1.943 | 0.24 | air | 6 in the patent, asphere |
| 8 | 6.61 | 0.787 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.971 | 0.687 | air | 8 in the patent, asphere |
| 10 | -2.164 | 0.4 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -4.074 | 0.176 | air | 10 in the patent, asphere |
| 12 | 1.236 | 0.594 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.005 | 0.525 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.086218 | -2.6786E-02 | 7.7602E-02 | -9.5343E-04 | 2.3808E-02 | -1.2384E-01 | 2.9173E-01 | -1.4491E-01 |
| 3 | -8.9979 | -2.4977E-01 | 2.7446E-01 | 2.4316E-01 | -5.1247E-01 | 5.173E-02 | 6.1404E-01 | -2.5706E-01 |
| 4 | -0.0063516 | -4.5347E-01 | 2.1657E-01 | -1.7735E-01 | -1.3617E-01 | 1.0974E-01 | 1.9514E-01 | -2.2129E-01 |
| 5 | 0.7446 | 2.3881E-02 | -2.957E-01 | 1.3071E-01 | 2.9945E-02 | -2.7168E-02 | -7.9005E-02 | 1.2867E-02 |
| 6 | 0.097742 | -2.3596E-01 | 1.3356E-01 | -7.6286E-03 | -1.9168E-03 | -4.3287E-03 | -2.8996E-03 | -4.6275E-03 |
| 7 | -0.068108 | -2.6504E-01 | 1.8756E-01 | -5.41E-02 | -1.8738E-03 | -3.4851E-03 | 6.0493E-03 | 3.0089E-03 |
| 8 | -24.722 | -1.9683E-02 | -4.7724E-03 | 3.3256E-02 | -1.4896E-02 | -6.4187E-03 | 2.2976E-03 | 6.6947E-04 |
| 9 | -0.82304 | -8.8648E-03 | -1.1811E-02 | 1.223E-02 | 1.9223E-03 | -5.8077E-04 | -1.2701E-04 | -3.0202E-04 |
| 10 | -25.824 | -3.0179E-02 | 6.8116E-03 | 5.4558E-04 | 7.9107E-04 | 1.3182E-04 | -1.4366E-04 | 1.462E-05 |
| 11 | 0.83161 | 3.1798E-02 | -1.2355E-02 | 4.0511E-03 | -2.108E-04 | 4.4854E-05 | 4.825E-05 | -1.5139E-05 |
| 12 | -6.1114 | -1.0098E-01 | 1.7367E-02 | -2.8052E-03 | 1.6987E-04 | 7.5111E-05 | 1.3269E-05 | -3.8887E-06 |
| 13 | -3.6004 | -5.9686E-02 | 1.3259E-02 | -2.0274E-03 | 9.9744E-05 | 1.5048E-05 | -2.3484E-06 | 8.0735E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.801 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.02 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
