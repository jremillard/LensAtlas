# Miniature camera lens, 7 elements, 4.591 mm, f/2

- lens: US9348113B2/table-9
- source: US9348113B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.591
- f_number: 2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.591 mm at
f/2, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.33584 | air | stop |
| 2 | 2.03058 | 0.590857 | 1.565 / 58 | element 1, asphere |
| 3 | 20.4411 | 0.095186 | air | asphere |
| 4 | 7.2165 | 0.23 | 1.607 / 26.6 | element 2, asphere |
| 5 | 2.2629 | 0.203986 | air | asphere |
| 6 | -25.8857 | 0.366806 | 1.565 / 58 | element 3, asphere |
| 7 | -3.6578 | 0.05 | air | asphere |
| 8 | 4.82993 | 0.23 | 1.583 / 30.2 | element 4, asphere |
| 9 | 4.65281 | 0.05 | air | asphere |
| 10 | 4.07572 | 0.2 | 1.607 / 26.6 | element 5, asphere |
| 11 | 3.34669 | 0.787677 | air | asphere |
| 12 | -26.3844 | 0.673693 | 1.565 / 58 | element 6, asphere |
| 13 | -3.02569 | 0.986435 | air | asphere |
| 14 | -2.52419 | 0.477982 | 1.514 / 56.8 | element 7, asphere |
| 15 | 4.97372 | 0.2 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.168846 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.191857 | 6.14386E-03 | -3.31769E-03 | 8.88009E-03 | -3.39721E-03 | 0 | 0 |
| 3 | 25.98754 | 2.32915E-02 | -1.52625E-02 | 1.70942E-02 | -1.0392E-02 | 0 | 0 |
| 4 | -50 | -2.49806E-02 | -7.01466E-03 | 4.64711E-03 | -3.1246E-03 | 0 | 0 |
| 5 | -4.999511 | 4.00683E-03 | -3.20652E-05 | -3.92503E-03 | 2.24376E-03 | 0 | 0 |
| 6 | -50 | 3.95467E-02 | 2.0334E-02 | 7.6577E-03 | -3.18162E-03 | 0 | 0 |
| 7 | -9.392737 | 2.109E-02 | 2.4308E-02 | 9.32984E-03 | 1.06022E-03 | 0 | 0 |
| 8 | -42.359197 | -1.42368E-02 | 1.78401E-04 | 5.05797E-04 | 7.36701E-04 | 0 | 0 |
| 9 | -47.139839 | -2.47822E-02 | -4.09121E-03 | 1.29767E-03 | 1.83292E-03 | 0 | 0 |
| 10 | -0.966022 | -3.22998E-03 | -1.22303E-03 | -5.29555E-04 | 8.63712E-05 | 1.13272E-04 | -5.84875E-05 |
| 11 | -0.488959 | -2.50181E-03 | -4.37624E-04 | -5.19599E-04 | -7.53064E-05 | 2.62827E-05 | -7.6211E-06 |
| 12 | 50 | -1.24457E-03 | -3.09245E-03 | -2.50603E-04 | 2.5838E-05 | -8.54214E-07 | -5.71425E-06 |
| 13 | -5.337175 | -8.76726E-03 | -1.0282E-03 | 9.21696E-05 | 3.49235E-05 | 4.63569E-06 | -1.72555E-06 |
| 14 | -0.340205 | -2.93139E-02 | 4.22896E-03 | 2.59804E-04 | 1.81189E-05 | -4.73923E-06 | -4.15107E-08 |
| 15 | -50 | -1.46251E-02 | 5.73622E-04 | -1.46156E-04 | 1.04247E-05 | 8.1657E-07 | -1.4218E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5913 | mm | 0.0184 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.9446 | mm | 0.0316 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.5279 | mm | 0.0442 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.4947 | mm | 0.06 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -417.085 | mm | 3.34 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -34.3868 | mm | 0.275 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.9865 | mm | 0.0479 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.1886 | mm | 0.0255 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
