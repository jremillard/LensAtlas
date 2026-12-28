# Miniature camera lens, 6 elements, 7.892 mm, f/2

- lens: US11774725B2/embodiment-3
- source: US11774725B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.892
- f_number: 2
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 7.892 mm at f/2, with a half
field of 23.5 degrees.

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
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.025 | air | stop in the patent, stop |
| 2 | 2.205 | 1.412 | 1.5267 / 76.6 | 1 in the patent, element 1, asphere |
| 3 | -205.718 | 0.196 | air | 2 in the patent, asphere |
| 4 | 26.322 | 0.321 | 1.5661 / 37.71 | 3 in the patent, element 2, asphere |
| 5 | 11.93 | 0.368 | air | 4 in the patent, asphere |
| 6 | -4.501 | 0.368 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | 16.169 | 0.391 | air | 6 in the patent, asphere |
| 8 | 7.817 | 0.32 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 16.097 | 1.574 | air | 8 in the patent, asphere |
| 10 | 131.83 | 0.33 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 6.761 | 0.148 | air | 10 in the patent, asphere |
| 12 | -87.365 | 0.925 | 1.6701 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | 436.824 | 0.25 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.677 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.2473E-03 | 3.9553E-04 | -1.952E-03 | 2.1242E-03 | -1.5168E-03 | 6.4181E-04 | -1.6276E-04 |
| 3 | 99 | 5.1161E-03 | -6.7191E-04 | -8.5498E-04 | 3.7453E-04 | -7.5663E-05 | 8.9216E-06 | -6.1661E-07 |
| 4 | 95.764 | 1.0351E-02 | 7.2409E-03 | -1.9299E-03 | -1.3538E-03 | 2.6209E-03 | -1.7217E-03 | 6.3402E-04 |
| 5 | 18.861 | 3.8414E-03 | 1.614E-02 | 8.2512E-03 | -2.6701E-02 | 3.1575E-02 | -2.0205E-02 | 6.658E-03 |
| 6 | 7.2704 | 2.5096E-02 | 5.8801E-02 | -7.6895E-02 | 6.913E-02 | -4.5668E-02 | 2.1039E-02 | -6.01E-03 |
| 7 | -98.728 | -1.1886E-02 | 7.9664E-02 | -1.1017E-01 | 1.1787E-01 | -1.0748E-01 | 6.9783E-02 | -2.8666E-02 |
| 8 | 18.389 | -1.1675E-01 | -2.3115E-03 | 7.5929E-02 | -2.0159E-01 | 2.7074E-01 | -2.2729E-01 | 1.1692E-01 |
| 9 | -98.538 | -6.8022E-02 | -1.0446E-02 | 6.143E-02 | -1.1242E-01 | 1.1827E-01 | -7.5724E-02 | 2.8848E-02 |
| 10 | 99 | -4.6121E-02 | -1.3629E-02 | 1.2305E-02 | -3.8383E-03 | 6.3842E-04 | -5.4445E-05 | 1.7427E-06 |
| 11 | 4.5586 | -2.6432E-02 | -1.5858E-02 | 1.1597E-02 | -4.5995E-03 | 1.0928E-03 | -1.5543E-04 | 1.2792E-05 |
| 12 | -99 | -5.3177E-03 | 3.3849E-03 | -2.2446E-03 | 4.2165E-04 | -3.6436E-05 | 1.6911E-06 | -4.3704E-08 |
| 13 | -99 | -2.6111E-02 | 5.7311E-03 | -6.1357E-04 | -1.0065E-04 | 2.6374E-05 | -8.8024E-07 | -2.7576E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.227E-05 | -1.2886E-06 |
| 3 | 2.2822E-08 | -3.4651E-10 |
| 4 | -1.193E-04 | 8.7968E-06 |
| 5 | -7.3415E-04 | -7.4375E-05 |
| 6 | 9.0682E-04 | -5.3349E-05 |
| 7 | 6.3895E-03 | -5.7498E-04 |
| 8 | -3.4307E-02 | 4.446E-03 |
| 9 | -5.8434E-03 | 4.7699E-04 |
| 10 | 3.5988E-08 | -2.6112E-09 |
| 11 | -5.5598E-07 | 9.8229E-09 |
| 12 | 5.9455E-10 | -3.3306E-12 |
| 13 | 3.2541E-08 | -1.0731E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.892 | mm | 0.0316 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.5 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
