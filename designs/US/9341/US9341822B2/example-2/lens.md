# Miniature camera lens, 6 elements, 4.17 mm, f/2.2

- lens: US9341822B2/example-2
- source: US9341822B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.17 mm at f/2.2, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.64 | 0.301 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.623 | 0.1 | air | stop, asphere |
| 3 | 2.548 | 0.731 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -3.6 | 0.03 | air | asphere |
| 5 | 12.413 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 3.003 | 0.827 | air | asphere |
| 7 | -2.554 | 0.502 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.644 | 0.008 | air | asphere |
| 9 | 2.582 | 0.628 | 1.6142 / 26 | element 5, asphere |
| 10 | 2.251 | 0.43 | air | asphere |
| 11 | -2.619 | 0.49 | 1.5346 / 56.1 | element 6, asphere |
| 12 | -45.373 | 0.04 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.695 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.029E-02 | -3.009E-03 | -6.611E-02 | 4.776E-02 | -2.396E-05 | -1.472E-02 | 4.271E-03 |
| 2 | 0 | -8.079E-02 | -9.49E-02 | -1.944E-02 | 2.897E-02 | 5.234E-02 | -5.654E-02 | 1.371E-02 |
| 3 | 0 | 3.895E-02 | -5.51E-02 | 6.493E-05 | 5.932E-03 | 1.95E-02 | -1.41E-02 | -9.727E-04 |
| 4 | 0 | 2.831E-02 | -2.611E-03 | 3.332E-03 | -1.855E-02 | 4.623E-03 | -6.681E-05 | -4.902E-04 |
| 5 | 0 | -1.498E-01 | 2.642E-02 | -6.17E-04 | 1.76E-03 | 1.409E-02 | -9.566E-03 | 2.152E-03 |
| 6 | 0 | -1.477E-01 | 4.201E-02 | -2.268E-03 | 1.714E-04 | -4.848E-03 | 7.816E-03 | -2.383E-03 |
| 7 | 0 | 1.46E-01 | -9.229E-02 | 7.149E-02 | -7.807E-02 | 5.476E-02 | -2.324E-02 | 3.971E-03 |
| 8 | 0 | 7.413E-02 | 2.13E-02 | -4.373E-03 | 2.217E-03 | -5.217E-03 | 1.817E-03 | 4.705E-05 |
| 9 | 0 | -1.645E-01 | 2.898E-02 | 1.46E-03 | -7.751E-03 | 1.221E-03 | 2.346E-04 | -3.068E-05 |
| 10 | 0 | -1.742E-01 | 4.358E-02 | -1.132E-02 | 1.136E-03 | 2.605E-04 | -6.787E-05 | 3.043E-06 |
| 11 | 0 | -1.212E-02 | 1.702E-02 | -3.251E-03 | 5.657E-04 | -7.834E-05 | 2.636E-06 | 3.396E-07 |
| 12 | 0 | -3.082E-02 | 2.153E-02 | -5.713E-03 | 5.587E-04 | 1.227E-05 | -5.832E-06 | 2.817E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
