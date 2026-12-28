# Wide-angle lens, 5 elements, 1 mm, f/2

- lens: US11092776B2/example-7
- source: US11092776B2
- example: Example 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 101.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 8
aspheric surfaces. The focal length is 1 mm at f/2, with a half field of 101.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 101.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 12.9882 | 1 | 1.713 / 53.94 | element 1 |
| 3 | 2.8235 | 2.2109 | air |  |
| 4 | 3.0637 | 0.8 | 1.544 / 55.86 | element 2, asphere |
| 5 | 1.1988 | 1.3276 | air | asphere |
| 6 | -7.3199 | 0.8 | 1.821 / 24.06 | element 3, asphere |
| 7 | -3.0703 | 1.228 | air | asphere |
| 8 | infinity | 0.6773 | air | stop |
| 9 | 2.491 | 1.4501 | 1.544 / 55.86 | element 4, asphere |
| 10 | -0.8062 | 0.05 | air | asphere |
| 11 | -0.7355 | 0.4 | 1.661 / 20.37 | element 5, asphere |
| 12 | -1.4915 | 0.4299 | air | asphere |
| 13 | infinity | 0.61 | 1.517 / 64.17 |  |
| 14 | infinity | 1.3525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 6.192286E-03 | -1.214209E-02 | 1.418989E-03 | -5.399502E-05 | 0 | 0 | 0 |
| 5 | -1.921853 | 1.285674E-01 | -5.864266E-02 | 5.84142E-03 | 0 | 0 | 0 | 0 |
| 6 | 0 | 1.876056E-02 | -2.015024E-03 | -3.969148E-04 | 0 | 0 | 0 | 0 |
| 7 | 0 | 1.97939E-02 | -5.589227E-03 | 1.657509E-03 | 0 | 0 | 0 | 0 |
| 9 | 0 | -2.675256E-02 | 1.095062E-01 | -2.907705E-01 | 3.885304E-01 | -2.892146E-01 | 8.304341E-02 | 0 |
| 10 | -0.9846783 | 2.033247E-01 | -3.524377E-02 | -9.827388E-02 | 5.249235E-02 | 4.562422E-02 | -5.270045E-02 | 1.445242E-02 |
| 11 | -0.9507131 | 2.656168E-01 | -9.713389E-02 | 4.875198E-02 | -3.502489E-02 | 3.347101E-02 | -9.378168E-03 | 0 |
| 12 | -0.5349122 | 9.762042E-02 | -2.498066E-02 | 6.027896E-02 | -3.937226E-02 | 1.510604E-02 | -1.821184E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 1.85 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
