# Camera lens, 4 elements, 2.1 mm, f/0.9895

- lens: US11092781B2/example-1
- source: US11092781B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 0.9895
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 4 elements and 3 aspheric surfaces. The focal length is 2.1 mm at f/0.9895.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 0.9895 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.102 | air | stop |
| 2 | 1.3010 | 0.637 | 1.535 / 56.11 | element 1 |
| 3 | 1.5400 | 0.188 | air | asphere |
| 4 | 2.2480 | 0.405 | 1.535 / 56.11 | element 2 |
| 5 | -10.3840 | 0.271 | air |  |
| 6 | -1.6890 | 0.67 | 1.535 / 56.11 | element 3 |
| 7 | -0.6390 | 0.1 | air | asphere |
| 8 | -2.4300 | 0.53 | 1.535 / 56.11 | element 4 |
| 9 | 4.6080 | 0.5 | air | asphere |
| 10 | infinity | 0.107 | 1.508 / 64.17 | filter or cover glass |
| 11 | infinity | 0.102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1 | -4.38E-02 | 4.3475E-01 | -9.248E-01 | 1.04091E+00 | -4.4E-01 |
| 7 | -5.1599 | -5.809E-01 | 1.49026E+00 | -1.9672E+00 | 1.30011E+00 | -3.324E-01 |
| 9 | -1 | -7.55E-02 | 2.4444E-01 | -2.012E-01 | 5.553E-02 | -4.9E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.0084 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- In the table of aspheric terms A is the conic constant and B stands for r^4. Only so do the rays
  meet.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
