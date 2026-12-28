# Miniature camera lens, 4 elements, 3.7 mm, f/2.8

- lens: US8289629B2/example-2
- source: US8289629B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Imaging optical system". It has 4
elements and 7 aspheric surfaces. The focal length is 3.7 mm at f/2.8, with a half field of 37
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.152 | 0.91 | 1.5283 / 56.45 | element 1, asphere |
| 2 | -2.0226 | 0.25 | 1.6402 / 23.38 | element 2, asphere |
| 3 | -11.9286 | 0.1 | air | asphere |
| 4 | infinity | 0.28 | air | stop |
| 5 | -4.3878 | 1.11 | 1.5886 / 30.21 | element 3, asphere |
| 6 | -1.0851 | 0.62 | air | asphere |
| 7 | -1.059 | 0.38 | 1.6412 / 23.9 | element 4, asphere |
| 8 | 10.2956 | 0.3 | air | asphere |
| 9 | infinity | 0.55 | 1.5183 / 64.14 |  |
| 10 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.8517 | 9.4524E-03 | -2.1465E-03 | -2.9327E-03 | 0 |
| 2 | -3.4376 | 1.1164E-02 | -1.6374E-02 | -8.0226E-03 | 0 |
| 3 | -5.2611 | -1.9814E-02 | -2.4063E-03 | -1.1128E-02 | 0 |
| 5 | 22.5764 | -8.7862E-02 | -5.6463E-02 | -7.0974E-02 | 0 |
| 6 | -2.484 | -1.3771E-01 | 3.5169E-03 | -2.4686E-02 | 0 |
| 7 | -2.5131 | -1.1306E-01 | -2.0534E-02 | 6.4892E-03 | 5.3082E-04 |
| 8 | -232.0398 | -3.2599E-02 | 7.1004E-03 | -9.0718E-04 | 3.4309E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
