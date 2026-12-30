# Miniature camera lens, 3 elements, 5.013 mm

- lens: US7532416B2/example-1
- source: US7532416B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.013
- half_field_deg: 33.463
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Panasonic Corporation from the patent "Imaging lens, imaging unit and
optical device". It has 3 elements and 6 aspheric surfaces. The focal length is 5.013 mm, with a
half field of 33.463 degrees.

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
- Half field: 33.463 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | air |  |
| 2 | 4.89911 | 1.152 | 1.60602 / 57.5 | element 1, asphere |
| 3 | -2.08542 | 0.6618 | air | asphere |
| 4 | -0.95475 | 0.987 | 1.58387 / 30.9 | element 2, asphere |
| 5 | -4.51679 | 0.3675 | air | asphere |
| 6 | 2.23064 | 2.1594 | 1.53116 / 56.0 | element 3, asphere |
| 7 | 6.60981 | 0.3 | air | asphere |
| 8 | infinity | 0.43 | 1.51633 / 64.1 | filter or cover glass |
| 9 | infinity | 1.004804 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 25.8408 | -6.84156E-02 | -6.21333E-02 | 1.07211E-02 | -9.07655E-02 | 1.35421E-02 | 1.17743E-01 | -1.68189E-01 |
| 3 | 1.33811 | -2.70276E-02 | -1.35115E-02 | -9.19301E-03 | 1.44867E-02 | -1.70906E-03 | -6.42628E-03 | 2.30094E-03 |
| 4 | -0.870576 | 1.31794E-01 | -4.89178E-02 | -4.57772E-02 | 1.71945E-01 | -1.90392E-01 | 9.95169E-02 | -2.01315E-02 |
| 5 | 3.44373 | 1.75876E-02 | 1.53343E-02 | 1.02894E-02 | -6.70791E-03 | -2.17982E-04 | 9.16302E-04 | -1.74721E-04 |
| 6 | -8.44035 | -6.94865E-03 | 2.9841E-04 | 2.78163E-04 | -6.31408E-05 | 4.89103E-06 | -9.36535E-08 | -2.19446E-08 |
| 7 | -3.42779 | -1.79099E-02 | 2.3641E-03 | -5.19999E-04 | 5.68945E-05 | -2.98338E-06 | 1.42863E-07 | -1.05161E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.013 | mm | 0.0201 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
