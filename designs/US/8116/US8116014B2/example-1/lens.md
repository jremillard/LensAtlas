# Miniature camera lens, 4 elements, 4.532 mm, f/2.83

- lens: US8116014B2/example-1
- source: US8116014B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.532
- f_number: 2.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens, camera module, and
imaging apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 4.532 mm at
f/2.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.83 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.753 | 0.7 | 1.531 / 55.4 | element 1, asphere |
| 2 | 99.176 | 0.085 | air | asphere |
| 3 | 9.927 | 0.44 | 1.614 / 25.5 | element 2, asphere |
| 4 | 2.943 | 0.997 | air | asphere |
| 5 | -20.466 | 0.767 | 1.531 / 55.4 | element 3, asphere |
| 6 | -2.421 | 0.6 | air | asphere |
| 7 | -4664.872 | 0.491 | 1.510 / 56.5 | element 4, asphere |
| 8 | 1.642 | 0.5 | air | asphere |
| 9 | infinity | 0.145 | 1.516 / 64.1 | filter or cover glass |
| 10 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.8385 | -2.915E-03 | 3.578E-02 | -2.369E-02 | -2.004E-02 | 1.084E-01 | -1.05E-01 | 7.265E-03 | 2.939E-02 |
| 2 | -98 | 2.04E-02 | -3.325E-02 | 6.091E-02 | -3.524E-02 | -9.887E-03 | -9.646E-02 | 1.025E-01 | 1.835E-02 |
| 3 | -22.62 | -5.563E-03 | 5.508E-02 | -7.271E-02 | 7.239E-02 | -1.152E-01 | -3.895E-02 | 1.935E-01 | -7.363E-02 |
| 4 | -2.036 | 2.608E-02 | -5.864E-02 | 2.063E-01 | -1.591E-01 | -5.602E-02 | 6.58E-02 | 9.22E-02 | -5.941E-02 |
| 5 | 8.851 | -3.426E-03 | -4.252E-02 | 3.177E-02 | 5.417E-02 | -8.12E-02 | -8.275E-03 | 5.353E-02 | -2.186E-02 |
| 6 | -48.25 | -2.051E-01 | 1.747E-02 | 8.064E-02 | -2.655E-02 | -1.453E-02 | 5.168E-03 | 7.69E-03 | -3.104E-03 |
| 7 | -90 | -1.823E-01 | -2.695E-02 | -8.447E-03 | 1.818E-02 | 1.097E-02 | -2.722E-03 | -1.256E-03 | 1.482E-04 |
| 8 | -8.71 | -1.022E-01 | 3.326E-02 | -2.904E-02 | 2.459E-02 | -1.466E-02 | 2.14E-03 | 1.417E-03 | -4.323E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.532 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
