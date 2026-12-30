# Miniature camera lens, 4 elements, 4.446 mm, f/2.81

- lens: US8116014B2/example-3
- source: US8116014B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.446
- f_number: 2.81
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Imaging lens, camera module, and
imaging apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 4.446 mm at
f/2.81.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.81 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.897 | 0.807 | 1.531 / 55.4 | element 1, asphere |
| 2 | 42.323 | 0.102 | air | asphere |
| 3 | 7.582 | 0.479 | 1.614 / 25.5 | element 2, asphere |
| 4 | 3.172 | 0.842 | air | asphere |
| 5 | -25.003 | 0.726 | 1.531 / 55.4 | element 3, asphere |
| 6 | -2.418 | 0.626 | air | asphere |
| 7 | infinity | 0.49 | 1.510 / 56.5 | element 4, asphere |
| 8 | 1.616 | 0.5 | air | asphere |
| 9 | infinity | 0.145 | 1.516 / 64.1 | filter or cover glass |
| 10 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.94982 | -5.644E-03 | 3.561E-02 | -3.956E-02 | -2.871E-02 | 1.141E-01 | -9.605E-02 | 8.473E-03 | 6.691E-03 |
| 2 | -96 | -8.87E-04 | -9.577E-02 | 1.665E-02 | -4.068E-02 | 2.096E-02 | -5.474E-02 | 1.138E-01 | -4.779E-02 |
| 3 | -50.97 | -2.177E-02 | -2.011E-02 | -1.002E-01 | 9.412E-02 | -8.467E-02 | -2.669E-02 | 1.855E-01 | -8.665E-02 |
| 4 | -11.61 | 3.178E-02 | -8.207E-02 | 2.156E-01 | -1.472E-01 | -5.947E-02 | 5.558E-02 | 8.834E-02 | -5.218E-02 |
| 5 | 8.981 | -5.115E-03 | -4.239E-02 | 3.183E-02 | 5.488E-02 | -8.082E-02 | -8.089E-03 | 5.34E-02 | -2.267E-02 |
| 6 | -49.18 | -2.08E-01 | 1.771E-02 | 8.272E-02 | -2.521E-02 | -1.4E-02 | 5.26E-03 | 7.59E-03 | -3.225E-03 |
| 7 | -91 | -1.891E-01 | -2.846E-02 | -8.073E-03 | 1.878E-02 | 1.145E-02 | -2.529E-03 | -1.26E-03 | 6.732E-05 |
| 8 | -9.124 | -1.004E-01 | 3.012E-02 | -2.578E-02 | 2.373E-02 | -1.471E-02 | 2.159E-03 | 1.422E-03 | -4.37E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.446 | mm | 0.0178 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
