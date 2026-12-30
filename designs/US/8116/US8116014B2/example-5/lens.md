# Miniature camera lens, 4 elements, 4.717 mm, f/2.79

- lens: US8116014B2/example-5
- source: US8116014B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.717
- f_number: 2.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens, camera module, and
imaging apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 4.717 mm at
f/2.79.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.79 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.711 | 0.806 | 1.531 / 55.4 | element 1, asphere |
| 2 | 37.803 | 0.1 | air | asphere |
| 3 | 9.178 | 0.479 | 1.614 / 25.5 | element 2, asphere |
| 4 | 2.792 | 0.823 | air | asphere |
| 5 | -12.290 | 0.959 | 1.531 / 55.4 | element 3, asphere |
| 6 | -2.612 | 0.583 | air | asphere |
| 7 | -4669.247 | 0.492 | 1.510 / 56.5 | element 4, asphere |
| 8 | 1.941 | 0.7 | air | asphere |
| 9 | infinity | 0.145 | 1.516 / 64.1 | filter or cover glass |
| 10 | infinity | 0.106 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.8521 | -2.602E-03 | 3.443E-02 | -1.843E-02 | -2.901E-02 | 1.047E-01 | -9.235E-02 | 2.047E-02 | 3.561E-04 |
| 2 | -100 | 3.549E-03 | -2.162E-02 | 1.659E-02 | -6.643E-02 | 4.126E-03 | -5.952E-02 | 1.121E-01 | -5.567E-02 |
| 3 | -51 | -9.587E-03 | 2.71E-02 | -8.252E-02 | 6.999E-02 | -1.225E-01 | -4.961E-02 | 1.822E-01 | -8.246E-02 |
| 4 | -4.15 | 2.878E-02 | -6.447E-02 | 2.219E-01 | -1.553E-01 | -6.888E-02 | 5.433E-02 | 9.366E-02 | -5.058E-02 |
| 5 | -10.353 | -2.037E-03 | -4.55E-02 | 2.696E-02 | 4.945E-02 | -7.914E-02 | -4.027E-03 | 5.498E-02 | -2.564E-02 |
| 6 | -51 | -1.955E-01 | 1.197E-02 | 7.42E-02 | -2.713E-02 | -1.34E-02 | 5.953E-03 | 7.788E-03 | -3.395E-03 |
| 7 | -96 | -1.766E-01 | -3.063E-02 | -9.553E-03 | 1.795E-02 | 1.107E-02 | -2.642E-03 | -1.235E-03 | 1.368E-04 |
| 8 | -9.104 | -1.027E-01 | 2.585E-02 | -2.651E-02 | 2.519E-02 | -1.502E-02 | 2.023E-03 | 1.414E-03 | -4.155E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.717 | mm | 0.0189 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
