# Miniature camera lens, 5 elements, 9.59 mm, f/2.8

- lens: US10545315B2/embodiment-7
- source: US10545315B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.59
- f_number: 2.8
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.59 mm at f/2.8, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.507 | air | stop |
| 2 | 2.833 | 1.8 | 1.545 / 56.1 | element 1, asphere |
| 3 | -12.825 | 0.152 | air | asphere |
| 4 | -6.882 | 0.784 | 1.65 / 21.5 | element 2, asphere |
| 5 | 2.751 | 0.378 | air | asphere |
| 6 | infinity | -0.1 | air |  |
| 7 | 2.608 | 1.055 | 1.661 / 20.3 | element 3, asphere |
| 8 | -5.325 | 0.212 | air | asphere |
| 9 | -2.512 | 0.463 | 1.661 / 20.3 | element 4, asphere |
| 10 | -11.76 | 0.568 | air | asphere |
| 11 | -8.702 | 0.705 | 1.544 / 56 | element 5, asphere |
| 12 | -200 | 1.296 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 2.067 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.10977 | -1.8577E-03 | -5.0615E-04 | 7.6452E-05 | -7.0711E-05 | 1.7927E-05 | -2.2843E-06 | 0 |
| 3 | -99 | 2.1274E-02 | -2.059E-02 | 1.0844E-02 | -4.3536E-03 | 1.139E-03 | -1.322E-04 | 0 |
| 4 | 12.786 | 4.653E-02 | -3.1468E-02 | 1.8955E-02 | -7.7852E-03 | 1.9417E-03 | -2.0365E-04 | 0 |
| 5 | -10.111 | 5.0047E-02 | -2.4214E-02 | 1.4457E-02 | -2.2696E-03 | -5.0344E-04 | 3.2834E-05 | 0 |
| 7 | -5.8464 | -5.0344E-03 | -1.9332E-03 | -2.4973E-03 | 2.1585E-03 | 1.1041E-03 | -7.0965E-04 | 0 |
| 8 | -99 | -7.4083E-02 | 6.7875E-02 | -8.1614E-02 | 6.0252E-02 | -2.1699E-02 | 2.8953E-03 | 0 |
| 9 | -17.855 | 8.2239E-02 | -3.7149E-02 | -1.2474E-02 | 1.5056E-02 | 6.1341E-03 | -8.7437E-03 | 2.0515E-03 |
| 10 | 51.4 | 2.0057E-01 | -1.1926E-01 | 9.0324E-02 | -8.589E-02 | 6.6129E-02 | -2.7788E-02 | 4.5595E-03 |
| 11 | 24.796 | -2.8513E-02 | 4.4313E-03 | -4.0148E-02 | 7.1412E-02 | -6.3208E-02 | 2.8417E-02 | -5.1721E-03 |
| 12 | 99 | -4.4281E-02 | 1.1817E-03 | 3.4416E-03 | -3.4632E-03 | 1.3159E-03 | -2.1773E-04 | 2.969E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.59 | mm | 0.0384 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.44 | mm | 0.0355 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.93 | mm | 0.0234 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.74 | mm | 0.134 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
