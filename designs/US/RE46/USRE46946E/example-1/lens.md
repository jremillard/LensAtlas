# Miniature camera lens, 5 elements, 3.903 mm, f/2.81

- lens: USRE46946E/example-1
- source: USRE46946E
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.903
- f_number: 2.81
- half_field_deg: 31.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
9 aspheric surfaces. The focal length is 3.903 mm at f/2.81, with a half field of 31.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.571 | 0.55 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -7.132 | 0.15 | air | asphere |
| 4 | -3.521 | 0.3 | 1.6142 / 26 | element 2 |
| 5 | -19.595 | 0.28 | air | asphere |
| 6 | -1.823 | 0.28 | 1.585 / 29 | element 3, asphere |
| 7 | -5.912 | 0.36 | air | asphere |
| 8 | 3.357 | 0.85 | 1.5247 / 56.2 | element 4, asphere |
| 9 | -1.613 | 0.3 | air | asphere |
| 10 | -2.617 | 0.33 | 1.5247 / 56.2 | element 5, asphere |
| 11 | 3.067 | 0.3 | air | asphere |
| 12 | infinity | 0.15 | 1.51633 / 64.12 |  |
| 13 | infinity | 0.8823 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1544427 | 1.976046E-02 | -1.793809E-02 | 0 | 0 |
| 3 | 1.06394 | 4.713006E-03 | -2.94512E-02 | 0 | 0 |
| 5 | 141.5349 | -2.371673E-02 | 1.311554E-02 | 0 | 0 |
| 6 | -2.72379 | -1.14738E-02 | -4.130846E-02 | -3.948624E-03 | 5.021037E-02 |
| 7 | -9.933691 | 3.758781E-03 | 1.719515E-02 | 1.736953E-02 | 1.092378E-02 |
| 8 | -22.41293 | -2.578027E-02 | -7.694008E-03 | -1.375408E-03 | 6.496087E-04 |
| 9 | 0.06248352 | 1.165596E-01 | -3.911326E-02 | 1.261679E-02 | 1.134638E-04 |
| 10 | 1.999301 | 3.503592E-02 | -3.907364E-02 | 1.551177E-02 | -3.231912E-03 |
| 11 | 0.2223974 | -9.602329E-02 | 7.338596E-03 | -1.181135E-03 | -3.315528E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.903 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
