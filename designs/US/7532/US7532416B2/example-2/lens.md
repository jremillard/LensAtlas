# Miniature camera lens, 3 elements, 5.026 mm

- lens: US7532416B2/example-2
- source: US7532416B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.026
- half_field_deg: 33.769
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Panasonic Corporation from the patent "Imaging lens, imaging unit and
optical device". It has 3 elements and 6 aspheric surfaces. The focal length is 5.026 mm, with a
half field of 33.769 degrees.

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
- Half field: 33.769 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | air |  |
| 2 | 4.89911 | 1.152 | 1.60602 / 57.5 | element 1, asphere |
| 3 | -2.08542 | 0.6618 | air | asphere |
| 4 | -0.95813 | 1.0269 | 1.58387 / 30.9 | element 2, asphere |
| 5 | -4.5325 | 0.3363 | air | asphere |
| 6 | 2.25852 | 2.1588 | 1.53116 / 56.0 | element 3, asphere |
| 7 | 6.6461 | 0.3 | air | asphere |
| 8 | infinity | 0.43 | 1.51633 / 64.1 | filter or cover glass |
| 9 | infinity | 1.019991 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 25.8408 | -6.84156E-02 | -6.21334E-02 | 1.0721E-02 | -9.07655E-02 | 1.35422E-02 | 1.17743E-01 | -1.68189E-01 |
| 3 | 1.33811 | -2.70276E-02 | -1.35115E-02 | -9.193E-03 | 1.44867E-02 | -1.70906E-03 | -6.42628E-03 | 2.30094E-03 |
| 4 | -0.870591 | 1.31839E-01 | -4.89233E-02 | -4.59445E-02 | 1.71757E-01 | -1.90481E-01 | 9.95151E-02 | -2.00899E-02 |
| 5 | 3.47582 | 1.77139E-02 | 1.52622E-02 | 1.02421E-02 | -6.72504E-03 | -2.21724E-04 | 9.16884E-04 | -1.73322E-04 |
| 6 | -8.50891 | -6.72094E-03 | 3.35327E-04 | 2.67567E-04 | -6.40441E-05 | 4.91179E-06 | -7.78488E-08 | -1.88608E-08 |
| 7 | -2.05058 | -1.78476E-02 | 2.25532E-03 | -5.22183E-04 | 5.74739E-05 | -2.94368E-06 | 1.43928E-07 | -1.05904E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.026 | mm | 0.0201 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
