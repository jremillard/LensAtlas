# Miniature camera lens, 5 elements, 3 mm, f/2.3

- lens: US8717688B2/embodiment-6
- source: US8717688B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.3
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.3, with a half field of
36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.121 | air | stop |
| 2 | 1.409 | 0.482 | 1.544 / 55.9 | element 1, asphere |
| 3 | -263.399 | 0.221 | air | asphere |
| 4 | -1.481 | 0.236 | 1.64 / 23.3 | element 2, asphere |
| 5 | -4.847 | 0.141 | air | asphere |
| 6 | 1.926 | 0.297 | 1.544 / 55.9 | element 3, asphere |
| 7 | 15.684 | 0.396 | air | asphere |
| 8 | -1.055 | 0.436 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.831 | 0.151 | air | asphere |
| 10 | 1.959 | 0.445 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.839 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.462 | 1.6844E-02 | 1.7832E-01 | -1.2742E+00 | 2.9936E+00 | -4.0863E+00 | 1.3267E+00 |
| 3 | -1 | -1.285E-01 | -2.5703E-01 | 2.9556E-01 | -1.4846E+00 | 2.204E+00 | -1.1185E+00 |
| 4 | -2.4474 | 6.6204E-02 | 6.1558E-02 | -7.4883E-01 | 9.7447E-01 | 7.3476E-01 | -7.7139E-01 |
| 5 | 8.583 | -4.2342E-03 | 5.5108E-01 | -8.6756E-01 | -1.2205E-01 | 1.7537E+00 | -1.2358E+00 |
| 6 | -11.251 | -2.0944E-01 | 4.2152E-01 | -1.6882E+00 | 4.1742E+00 | -7.1344E+00 | 4.1876E+00 |
| 7 | 20 | -1.0855E-01 | -3.5966E-01 | 1.2023E+00 | -1.8871E+00 | 9.6586E-01 | 6.0564E-02 |
| 8 | -1.3446 | 8.4253E-03 | -4.0975E-01 | 5.1366E-01 | 9.5254E-01 | -1.4895E+00 | 5.1087E-01 |
| 9 | -3.3353 | -3.5031E-01 | 5.5438E-01 | -9.6633E-01 | 1.3925E+00 | -9.0395E-01 | 2.0348E-01 |
| 10 | -26.536 | -1.6213E-01 | 4.6923E-04 | 9.088E-02 | -8.8936E-02 | 3.4924E-02 | -4.7105E-03 |
| 11 | -5.1327 | -1.7633E-01 | 1.3103E-01 | -8.2955E-02 | 3.2142E-02 | -7.1546E-03 | 6.9266E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.43 | mm | 0.0274 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.26 | mm | 0.0341 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.19 | mm | 0.0255 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
