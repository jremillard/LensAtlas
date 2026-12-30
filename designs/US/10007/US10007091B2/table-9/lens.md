# Miniature camera lens, 6 elements, 4.394 mm, f/2.04

- lens: US10007091B2/table-9
- source: US10007091B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.394
- f_number: 2.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AO ETHER OPTRONICS (SHENZHEN) LIMITED from the patent "Lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.394 mm at f/2.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.04 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.361414 | air | stop |
| 2 | 1.845761 | 0.547447 | 1.669 / 55.418 | element 1, asphere |
| 3 | 4.539083 | 0.136004 | air | asphere |
| 4 | 6.773884 | 0.27 | 1.643 / 22.465 | element 2, asphere |
| 5 | 3.490992 | 0.326584 | air | asphere |
| 6 | 13.375805 | 0.653316 | 1.535 / 55.711 | element 3, asphere |
| 7 | -6.384412 | 0.1581 | air | asphere |
| 8 | -2.927268 | 0.295646 | 1.643 / 22.465 | element 4, asphere |
| 9 | -5.270166 | 0.294125 | air | asphere |
| 10 | -34.740008 | 0.538441 | 1.535 / 55.711 | element 5, asphere |
| 11 | -1.550474 | 0.394455 | air | asphere |
| 12 | -2.712102 | 0.516925 | 1.535 / 55.711 | element 6, asphere |
| 13 | 2.642322 | 0.198183 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.167 | filter or cover glass |
| 15 | infinity | 0.805775 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.85262 | 1.775E-02 | 1.309E-02 | -3.3E-03 | -7.8E-04 | 4.47E-03 | -1E-03 |
| 3 | -0.01054 | -5.41E-02 | 3.217E-02 | 3.593E-02 | -1.031E-01 | 1.0606E-01 | -3.949E-02 |
| 4 | -17.0554 | -1.3872E-01 | 1.594E-01 | -6.359E-02 | -4.99E-02 | 9.482E-02 | -4.441E-02 |
| 5 | -13.7146 | -6.149E-02 | 1.331E-01 | -9.271E-02 | 6.907E-02 | -4.623E-02 | 2.061E-02 |
| 6 | -89.9062 | -6.652E-02 | -5.056E-02 | 2.858E-02 | 5.389E-02 | -1.4574E-01 | 7.951E-02 |
| 7 | -90 | -5.799E-02 | -9.52E-02 | 1.926E-02 | 1.602E-02 | -1.182E-02 | 3.38E-03 |
| 8 | 3.98719 | 5.335E-02 | -1.687E-01 | 1.4273E-01 | -6.148E-02 | 2.403E-02 | -4.67E-03 |
| 9 | 0 | -2.9E-02 | -6.586E-02 | 6.264E-02 | -1.917E-02 | -4.2E-04 | 1.11E-03 |
| 10 | -1.0241 | -6.409E-02 | -4.45E-03 | -1E-04 | 5.4E-04 | -2.02E-03 | 7.4E-04 |
| 11 | -0.69648 | 7.49E-02 | -2.851E-02 | 1.907E-02 | -5.8E-03 | 8.1E-04 | -4.7E-05 |
| 12 | 0 | -2.202E-02 | 1.379E-02 | -9.7E-04 | -5.4E-05 | 4.9E-06 | 4.3E-07 |
| 13 | -17.1998 | -3.855E-02 | 8.71E-03 | -1.89E-03 | 2.4E-04 | -1.9E-05 | 7.4E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.394 | mm | 0.0176 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
