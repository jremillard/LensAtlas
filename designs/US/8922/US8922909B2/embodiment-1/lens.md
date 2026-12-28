# Miniature camera lens, 5 elements, 3.74 mm, f/2.2

- lens: US8922909B2/embodiment-1
- source: US8922909B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.2
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.74 mm at f/2.2, with a
half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.175 | air | stop |
| 2 | 2.032 | 0.47 | 1.544 / 55.9 | element 1, asphere |
| 3 | -263.946 | 0.03 | air | asphere |
| 4 | 2.181 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.412 | 0.284 | air | asphere |
| 6 | 124.009 | 0.551 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.808 | 0.498 | air | asphere |
| 8 | -0.63 | 0.32 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.049 | 0.03 | air | asphere |
| 10 | 1.268 | 1.02 | 1.535 / 55.7 | element 5, asphere |
| 11 | 2.031 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.646 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0714 | -8.4108E-03 | -1.5168E-03 | 1.8056E-03 | -8.8081E-02 | 2.0966E-01 | -2.2964E-01 | 7.1422E-02 |
| 3 | 5 | 3.1583E-02 | 2.9537E-02 | -6.1921E-02 | -1.8644E-01 | 2.7117E-01 | -2.164E-01 | 7.6083E-02 |
| 4 | -15.565 | 5.0526E-02 | -3.0609E-02 | -7.9384E-02 | -2.6755E-02 | -5.7592E-02 | 1.9413E-02 | 1.5743E-02 |
| 5 | -6.2105 | 5.8404E-02 | -1.5144E-02 | -4.2118E-01 | 1.5195E+00 | -2.9598E+00 | 2.6977E+00 | -9.1379E-01 |
| 6 | 5 | -6.3337E-02 | -4.9594E-03 | 5.3428E-03 | -8.6243E-03 | -3.6756E-02 | 3.0051E-01 | -1.9391E-01 |
| 7 | 3.9473 | 5.3711E-03 | -1.5353E-01 | 4.353E-01 | -6.7201E-01 | 6.3073E-01 | -2.2943E-01 | 2.8931E-02 |
| 8 | -3.8979 | -2.5165E-01 | 2.6756E-01 | -4.2684E-02 | -3.9255E-02 | 1.1619E-02 | 2.4649E-02 | -1.619E-02 |
| 9 | -0.76363 | 1.0144E-01 | 4.4522E-03 | 3.3889E-02 | -1.9174E-03 | -4.8088E-03 | -1.6018E-03 | 7.6164E-04 |
| 10 | -13.482 | -9.9728E-02 | 5.1553E-02 | -3.0815E-02 | 1.0557E-02 | -1.5922E-03 | 7.938E-05 | 3.2837E-07 |
| 11 | -11.042 | -4.8309E-02 | 1.2017E-02 | -3.926E-03 | 5.7301E-04 | 4.2376E-06 | -1.1853E-05 | 9.7578E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.06 | mm | 0.0565 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.05 | mm | 0.0404 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.51 | mm | 0.0281 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
