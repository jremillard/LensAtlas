# Miniature camera lens, 4 elements, 2.5 mm, f/2.1

- lens: US10209485B2/example-4
- source: US10209485B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 2.1
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.5 mm at f/2.1, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.126 | air | stop |
| 2 | 1.149 | 0.429 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 3.845 | 0.312 | air | asphere |
| 4 | -4.009 | 0.205 | 1.6503 / 21.54 | element 2, asphere |
| 5 | -13.683 | 0.169 | air | asphere |
| 6 | -2.895 | 0.661 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -0.73 | 0.044 | air | asphere |
| 8 | 2.508 | 0.435 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 0.654 | 0.271 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.584 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.097E-02 | -2.031E-01 | 8.869E-01 | -1.961E+00 | 0 | 0 | 0 |
| 3 | 0 | -7.734E-02 | -4.961E-01 | 6.684E-01 | -1.875E+00 | -3.164E+00 | 5.54E+00 | 0 |
| 4 | 0 | -5.25E-01 | -1.055E+00 | 3.316E+00 | -9.032E+00 | 1.268E+01 | 0 | 0 |
| 5 | 45.11 | -1.88E-01 | -6.153E-01 | 1.779E+00 | -2.449E+00 | 3.517E+00 | -7.234E-01 | 0 |
| 6 | 0 | 3.521E-01 | -5.472E-01 | 6.198E-01 | -3.406E-01 | 4.21E-02 | 2.018E-03 | 0 |
| 7 | -3.913 | -2.534E-01 | 5.865E-01 | -8.981E-01 | 1.319E+00 | -1.106E+00 | 4.453E-01 | -6.954E-02 |
| 8 | 0 | -5.003E-01 | 4.381E-01 | -3.908E-01 | 2.952E-01 | -1.321E-01 | 3.042E-02 | -2.829E-03 |
| 9 | -4.785 | -2.374E-01 | 2.116E-01 | -1.574E-01 | 7.79E-02 | -2.393E-02 | 4.046E-03 | -2.831E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.79 | mm | 0.0703 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
