# Miniature camera lens, 5 elements, 2.92 mm, f/2.08

- lens: US8693108B2/embodiment-3
- source: US8693108B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 2.08
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.92 mm at f/2.08, with a half field
of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.144 | air | stop |
| 2 | 1.394 | 0.53 | 1.535 / 56.3 | element 1, asphere |
| 3 | 23.109 | 0.266 | air | asphere |
| 4 | -1.295 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | -2.686 | 0.067 | air | asphere |
| 6 | 2.21 | 0.302 | 1.544 / 55.9 | element 3, asphere |
| 7 | 41.667 | 0.36 | air | asphere |
| 8 | -1.148 | 0.489 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.626 | 0.06 | air | asphere |
| 10 | 3.423 | 0.374 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.674 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.4717 | 1.7999E-02 | 2.301E-01 | -1.389E+00 | 3.2587E+00 | -4.0968E+00 | 1.3267E+00 |
| 3 | 10 | -1.1302E-01 | -3.2532E-01 | 4.0844E-01 | -1.5411E+00 | 2.1875E+00 | -1.1185E+00 |
| 4 | -2.754 | 7.4733E-02 | -2.1034E-01 | -2.0637E-01 | 5.2996E-01 | 7.3954E-01 | -7.7139E-01 |
| 5 | -16.678 | -7.0864E-02 | 5.3593E-01 | -7.6414E-01 | -1.5536E-01 | 1.7505E+00 | -1.2232E+00 |
| 6 | -17.951 | -1.9723E-01 | 4.7155E-01 | -1.8328E+00 | 4.3989E+00 | -7.1383E+00 | 4.1677E+00 |
| 7 | -20 | -1.2097E-01 | -3.8122E-01 | 1.2589E+00 | -1.8699E+00 | 9.1349E-01 | 6.6429E-02 |
| 8 | -0.75577 | -1.5187E-02 | -3.7454E-01 | 5.1757E-01 | 9.5291E-01 | -1.4895E+00 | 5.1843E-01 |
| 9 | -3.5827 | -3.9053E-01 | 5.5357E-01 | -9.5666E-01 | 1.3978E+00 | -9.0242E-01 | 2.0177E-01 |
| 10 | -89.664 | -1.5196E-01 | -5.9941E-03 | 8.1272E-02 | -8.9404E-02 | 3.5154E-02 | -4.2032E-03 |
| 11 | -6.3329 | -1.7302E-01 | 1.2834E-01 | -8.38E-02 | 3.2323E-02 | -7.0599E-03 | 6.5483E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.12 | mm | 0.033 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.28 | mm | 0.0342 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.65 | mm | 0.0132 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
