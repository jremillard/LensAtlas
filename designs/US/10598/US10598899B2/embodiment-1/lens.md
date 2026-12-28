# Miniature camera lens, 6 elements, 3.805 mm, f/2

- lens: US10598899B2/embodiment-1
- source: US10598899B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.805
- f_number: 2
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 3.805 mm at f/2, with a half
field of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop in the patent, stop |
| 2 | 1.38956 | 0.561 | 1.5441 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 5.57788 | 0.082 | air | 2 in the patent, asphere |
| 4 | 6.7773 | 0.219 | 1.6606 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.91271 | 0.285 | air | 4 in the patent, asphere |
| 6 | 9.78303 | 0.276 | 1.5441 / 56.04 | 5 in the patent, element 3, asphere |
| 7 | 15.13284 | 0.108 | air | 6 in the patent, asphere |
| 8 | 15.99095 | 0.302 | 1.6398 / 23.27 | 7 in the patent, element 4, asphere |
| 9 | 6.37355 | 0.31 | air | 8 in the patent, asphere |
| 10 | 7.10532 | 0.544 | 1.5441 / 56.04 | 9 in the patent, element 5, asphere |
| 11 | -1.71605 | 0.486 | air | 10 in the patent, asphere |
| 12 | -1.77685 | 0.357 | 1.5441 / 56.04 | 11 in the patent, element 6, asphere |
| 13 | 3.36565 | 0.4 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.253 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.00065558 | -5.4375E-04 | 8.6322E-02 | -2.7718E-01 | 5.3073E-01 | -4.7154E-01 | 1.7061E-01 | 2.3864E-03 |
| 3 | 0.082164 | -1.0773E-01 | 2.3195E-01 | -5.121E-01 | 1.3286E+00 | -2.3469E+00 | 2.3204E+00 | -1.0053E+00 |
| 4 | -0.041642 | -1.8689E-01 | 2.4217E-01 | -3.1336E-02 | 2.3387E-01 | -1.5627E+00 | 2.5158E+00 | -1.3823E+00 |
| 5 | 0.012757 | -1.3056E-01 | 4.0016E-01 | -9.3848E-01 | 2.2252E+00 | -3.2339E+00 | 2.2792E+00 | -4.7875E-01 |
| 6 | 0.062201 | -1.2857E-01 | 1.6377E-01 | -1.0951E+00 | 2.1149E+00 | -1.779E+00 | -5.7415E-01 | 1.2655E+00 |
| 7 | -3.8298 | -3.2356E-01 | 1.0662E+00 | -3.2846E+00 | 5.3838E+00 | -5.0306E+00 | 2.0854E+00 | -6.391E-02 |
| 8 | 2.3246 | -6.0876E-01 | 1.6135E+00 | -3.5936E+00 | 5.5683E+00 | -5.5762E+00 | 3.2341E+00 | -8.1375E-01 |
| 9 | 0.0026776 | -5.0754E-01 | 8.1161E-01 | -1.0491E+00 | 8.3855E-01 | -2.1541E-01 | -1.0293E-01 | 5.317E-02 |
| 10 | -0.46253 | -1.6682E-01 | 3.351E-02 | 2.1252E-02 | -5.6884E-02 | 4.5911E-02 | -1.4595E-02 | 1.6319E-03 |
| 11 | -5.0282 | -2.8887E-02 | -4.9679E-02 | 7.3217E-02 | -2.8189E-02 | 2.8317E-03 | 4.6712E-04 | -8.4271E-05 |
| 12 | -7.6988 | -2.3314E-01 | 1.6864E-01 | -5.7082E-02 | 1.1976E-02 | -1.6806E-03 | 1.4928E-04 | -6.2829E-06 |
| 13 | -31.205 | -1.0881E-01 | 6.8052E-02 | -3.0327E-02 | 8.5381E-03 | -1.489E-03 | 1.4455E-04 | -5.8533E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.805 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.248 | mm | 0.026 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.912 | mm | 0.0633 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 49.956 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.77 | mm | 0.134 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.597 | mm | 0.0208 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.086 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.7 deg | 3.16 | mm | 0.0632 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
