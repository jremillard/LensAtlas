# Miniature camera lens, 3 elements, 5.038 mm

- lens: US7532416B2/example-5
- source: US7532416B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.038
- half_field_deg: 33.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Panasonic Corporation from the patent "Imaging lens, imaging unit and
optical device". It has 3 elements and 6 aspheric surfaces. The focal length is 5.038 mm, with a
half field of 33.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 33.42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | air |  |
| 2 | 4.89864 | 1.1632 | 1.60602 / 57.5 | element 1, asphere |
| 3 | -2.10663 | 0.6586 | air | asphere |
| 4 | -0.95927 | 0.9151 | 1.58387 / 30.9 | element 2, asphere |
| 5 | -4.74767 | 0.4043 | air | asphere |
| 6 | 2.22455 | 2.1242 | 1.53116 / 56.0 | element 3, asphere |
| 7 | 8.24416 | 0.3 | air | asphere |
| 8 | infinity | 0.43 | 1.51633 / 64.1 | filter or cover glass |
| 9 | infinity | 1.088988 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 25.6578 | -6.51569E-02 | -6.197E-02 | 3.22834E-03 | -9.17943E-02 | 3.03517E-02 | 1.30271E-01 | -1.88547E-01 |
| 3 | 1.34723 | -2.89314E-02 | -1.32113E-02 | -8.12905E-03 | 1.45408E-02 | -2.42841E-03 | -6.94103E-03 | 2.93831E-03 |
| 4 | -0.863825 | 1.30469E-01 | -4.72208E-02 | -4.58781E-02 | 1.71E-01 | -1.90131E-01 | 1.00571E-01 | -2.04289E-02 |
| 5 | 3.43006 | 1.71864E-02 | 1.52386E-02 | 1.02819E-02 | -6.77267E-03 | -2.27277E-04 | 9.20742E-04 | -1.70615E-04 |
| 6 | -7.8682 | -9.6261E-03 | 7.39677E-04 | 2.03989E-04 | -6.48984E-05 | 4.97891E-06 | -7.77507E-08 | -8.26887E-09 |
| 7 | 1.62582 | -1.60072E-02 | 1.82955E-03 | -4.98787E-04 | 5.84831E-05 | -3.22768E-06 | 1.19122E-07 | -7.79576E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.038 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
