# Miniature camera lens, 5 elements, 9.98 mm, f/2.7

- lens: US10288845B2/embodiment-4
- source: US10288845B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.98
- f_number: 2.7
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.98 mm at f/2.7, with a half field of 14.5 degrees.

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
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.949 | 2.116 | 1.545 / 56 | element 1, asphere |
| 2 | -10.598 | 0.05 | air | asphere |
| 3 | infinity | 0.107 | air | stop |
| 4 | -2.403 | 0.2 | 1.639 / 23.5 | element 2, asphere |
| 5 | -15.37 | 0.089 | air | asphere |
| 6 | -56.459 | 0.498 | 1.544 / 56 | element 3, asphere |
| 7 | -3.112 | 0.175 | air | asphere |
| 8 | -23.142 | 0.262 | 1.544 / 56 | element 4, asphere |
| 9 | 2.323 | 0.268 | air | asphere |
| 10 | 1.768 | 0.406 | 1.66 / 20.4 | element 5, asphere |
| 11 | 2.537 | 1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 4.519 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.36612 | -2.9657E-03 | 1.4642E-03 | -1.3584E-03 | 2.914E-04 | -1.9457E-05 | -1.022E-05 | 1.5438E-06 |
| 2 | 23.445 | -5.6473E-02 | 1.0361E-01 | -8.4153E-02 | 3.548E-02 | -8.0682E-03 | 9.2956E-04 | -4.1348E-05 |
| 4 | -11.676 | -2.2821E-02 | 1.1435E-01 | -8.3867E-02 | 2.3893E-02 | -2.2457E-04 | -1.0618E-03 | 1.4196E-04 |
| 5 | 97.346 | 1.4273E-01 | -3.8781E-01 | 7.6676E-01 | -7.6468E-01 | 4.0635E-01 | -1.0979E-01 | 1.1998E-02 |
| 6 | 99 | 7.4833E-02 | -4.2321E-01 | 9.5935E-01 | -1.0253E+00 | 5.7957E-01 | -1.6584E-01 | 1.8989E-02 |
| 7 | -18.308 | -2.3988E-02 | 7.2454E-02 | 1.6796E-01 | -3.9712E-01 | 3.2106E-01 | -1.1422E-01 | 1.4916E-02 |
| 8 | -99 | -2.3233E-01 | 7.1637E-01 | -9.6179E-01 | 6.8437E-01 | -2.6672E-01 | 5.2866E-02 | -4.3834E-03 |
| 9 | -22.617 | -1.873E-01 | 6.526E-01 | -9.6398E-01 | 7.9329E-01 | -3.76E-01 | 9.4805E-02 | -9.7913E-03 |
| 10 | -7.0914 | -4.7426E-02 | 1.7447E-01 | -2.4064E-01 | 1.8303E-01 | -7.88E-02 | 1.7755E-02 | -1.6196E-03 |
| 11 | -2.2231 | -7.0313E-02 | 9.8804E-02 | -1.2037E-01 | 9.2238E-02 | -4.0626E-02 | 9.3174E-03 | -8.5964E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.98 | mm | 0.0399 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.49 | mm | 0.0359 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.03 | mm | 0.0482 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.87 | mm | 0.031 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.31 | mm | 0.0585 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
