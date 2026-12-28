# Miniature camera lens, 6 elements, 3.84 mm, f/2.16

- lens: US10203482B2/example-7
- source: US10203482B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.84
- f_number: 2.16
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.84 mm at f/2.16, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.271 | air | stop |
| 2 | 1.437 | 0.591 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 5.668 | 0.026 | air | asphere |
| 4 | 6.528 | 0.223 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.922 | 0.265 | air | asphere |
| 6 | 4.617 | 0.353 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 5.829 | 0.278 | air | asphere |
| 8 | 6.839 | 0.32 | 1.6391 / 23.25 | element 4, asphere |
| 9 | 6.074 | 0.268 | air | asphere |
| 10 | -43.898 | 0.535 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.21 | 0.059 | air | asphere |
| 12 | -17.664 | 0.508 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.041 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.565 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.9773 | 3.518E-02 | 3.941E-02 | -1.363E-01 | 2.039E-01 | -1.466E-01 | 0 | 0 |
| 3 | 0 | -3.66E-01 | 8.299E-01 | -9.798E-01 | 3.843E-01 | 0 | 0 | 0 |
| 4 | 0 | -3.85E-01 | 1.059E+00 | -1.209E+00 | 5.213E-01 | 1.708E-02 | 0 | 0 |
| 5 | -25 | 2.674E-02 | 2.69E-01 | -1.997E-01 | 2.175E-02 | 1.112E-01 | 0 | 0 |
| 6 | 0 | -1.661E-01 | 1.42E-01 | -2.435E-01 | 2.078E-01 | 0 | 0 | 0 |
| 7 | 0 | -1.178E-01 | -6.37E-02 | 1.589E-01 | -2.506E-01 | 1.634E-01 | 0 | 0 |
| 8 | 0.00000653 | -7.49E-02 | -2.533E-01 | 6.735E-01 | -9.884E-01 | 6.864E-01 | -1.864E-01 | 0 |
| 9 | 0 | -8.154E-02 | -1.514E-01 | 3.608E-01 | -4.596E-01 | 3.307E-01 | -1.209E-01 | 1.717E-02 |
| 10 | 0 | 8.974E-02 | -1.013E-01 | 4.82E-03 | 4.231E-03 | 0 | 0 | 0 |
| 11 | -8.613 | 6.549E-02 | 8.292E-02 | -1.933E-01 | 1.345E-01 | -4.861E-02 | 9.361E-03 | -7.565E-04 |
| 12 | 0 | -8.688E-02 | -2.917E-02 | 4.679E-02 | -1.659E-02 | 2.523E-03 | -1.415E-04 | -7.668E-07 |
| 13 | -8.102 | -8.975E-02 | 2.903E-02 | -6.732E-03 | 9.187E-04 | -6.836E-05 | 2.511E-06 | -3.133E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.84 | mm | 0.0154 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.14 | mm | 0.0628 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
