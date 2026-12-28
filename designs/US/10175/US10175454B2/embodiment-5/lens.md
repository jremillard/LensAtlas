# Wide-angle lens, 6 elements, 2.1 mm, f/2.05

- lens: US10175454B2/embodiment-5
- source: US10175454B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.05
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 2.1 mm at f/2.05, with a half field of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.287 | 2.664 | 1.804 / 46.6 | element 1 |
| 2 | 4.486 | 4.666 | air |  |
| 3 | -6.29 | 2.865 | 1.614 / 26 | element 2, asphere |
| 4 | -4.236 | 1.26 | air | asphere |
| 5 | 13.322 | 2.299 | 1.544 / 56 | element 3, asphere |
| 6 | -2.763 | -0.136 | air | asphere |
| 7 | infinity | 0.395 | air | stop |
| 8 | 12.838 | 0.45 | 1.661 / 20.3 | element 4, asphere |
| 9 | 2.206 | 0.146 | air | asphere |
| 10 | 3.447 | 1.644 | 1.544 / 56 | element 5, asphere |
| 11 | -2.507 | 0.891 | air | asphere |
| 12 | -66.398 | 0.608 | 1.642 / 22.5 | element 6, asphere |
| 13 | 2.473 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.447 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -8.3343 | -7.8971E-04 | -8.8188E-07 | -4.8733E-06 | 3.6395E-07 | -6.2734E-09 | 0 | 0 |
| 4 | -7.2168 | 9.8146E-05 | -1.6008E-04 | 1.4945E-05 | -7.25E-07 | 1.8993E-08 | 0 | 0 |
| 5 | -8.6422 | 1.1312E-02 | -5.7397E-03 | 1.451E-03 | -2.6676E-04 | 1.6731E-05 | 0 | 0 |
| 6 | -19.731 | -3.6872E-02 | 2.6618E-02 | -1.9495E-02 | 8.1813E-03 | -1.5434E-03 | 7.2421E-05 | 0 |
| 8 | 49.843 | 7.0407E-03 | -4.4012E-02 | 1.9285E-02 | 8.5727E-04 | -3.4111E-03 | 0 | 0 |
| 9 | -2.9116 | -5.58E-02 | 3.3265E-02 | -2.9886E-02 | 2.0911E-02 | -7.9973E-03 | 1.0954E-03 | 0 |
| 10 | 1.3818 | -4.8967E-02 | 3.9019E-02 | -3.8565E-02 | 2.742E-02 | -1.0651E-02 | 2.0642E-03 | -1.5763E-04 |
| 11 | -4.7441 | -5.3139E-02 | 2.884E-02 | -2.5792E-02 | 1.984E-02 | -9.2519E-03 | 2.3107E-03 | -2.2171E-04 |
| 12 | -99 | -1.7123E-01 | 6.205E-02 | -2.0536E-02 | 6.071E-03 | -1.5556E-03 | 2.8104E-04 | -2.1169E-05 |
| 13 | -12.321 | -7.7343E-02 | 2.9154E-02 | -8.677E-03 | 1.7516E-03 | -2.2666E-04 | 1.7037E-05 | -5.5522E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.38 | mm | 0.059 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.81 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.43 | mm | 0.0354 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
