# Miniature camera lens, 3 elements, 4.999 mm

- lens: US7532416B2/example-3
- source: US7532416B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.999
- half_field_deg: 33.615
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Panasonic Corporation from the patent "Imaging lens, imaging unit and
optical device". It has 3 elements and 6 aspheric surfaces. The focal length is 4.999 mm, with a
half field of 33.615 degrees.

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
- Half field: 33.615 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | air |  |
| 2 | 4.89911 | 1.152 | 1.60602 / 57.5 | element 1, asphere |
| 3 | -2.08542 | 0.6618 | air | asphere |
| 4 | -0.9582 | 1.0272 | 1.58387 / 30.9 | element 2, asphere |
| 5 | -4.53286 | 0.336 | air | asphere |
| 6 | 2.24956 | 2.2162 | 1.53116 / 56.0 | element 3, asphere |
| 7 | 6.57816 | 0.3 | air | asphere |
| 8 | infinity | 0.43 | 1.51633 / 64.1 | filter or cover glass |
| 9 | infinity | 0.964632 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 25.8408 | -6.84156E-02 | -6.21334E-02 | 1.0721E-02 | -9.07655E-02 | 1.35422E-02 | 1.17743E-01 | -1.68189E-01 |
| 3 | 1.33811 | -2.70276E-02 | -1.35115E-02 | -9.193E-03 | 1.44867E-02 | -1.70906E-03 | -6.42628E-03 | 2.30094E-03 |
| 4 | -0.870481 | 1.3182E-01 | -4.89328E-02 | -4.59531E-02 | 1.71754E-01 | -1.90477E-01 | 9.95204E-02 | -2.00904E-02 |
| 5 | 3.47671 | 1.7717E-02 | 1.52602E-02 | 1.02408E-02 | -6.72558E-03 | -2.21879E-04 | 9.16894E-04 | -1.73257E-04 |
| 6 | -8.37097 | -6.17947E-03 | 5.63553E-04 | 2.28399E-04 | -6.1881E-05 | 5.00436E-06 | -9.86419E-08 | -1.25937E-08 |
| 7 | -2.93906 | -1.65471E-02 | 2.09079E-04 | -4.91484E-04 | 5.77343E-05 | -3.23446E-06 | 1.25237E-07 | -6.90898E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.999 | mm | 0.02 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
