# Miniature camera lens, 4 elements, 2.084 mm

- lens: US7457053B2/table-5
- source: US7457053B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.084
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature imaging
optical system". It has 4 elements and 4 aspheric surfaces. The focal length is 2.084 mm, with a
half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1538 | air | stop |
| 2 | 0.9969 | 0.25 | 1.4431 / 49 | element 1, asphere |
| 3 | infinity | 0.6 | 1.474 / 65.4 | filter or cover glass |
| 4 | infinity | 0.13 | 1.4821 / 51.3 | element 2 |
| 5 | 4.1189 | 0.3807 | air | asphere |
| 6 | 0.9739 | 0.1193 | 1.4431 / 49 | element 3, asphere |
| 7 | infinity | 0.4 | 1.474 / 65.4 | filter or cover glass |
| 8 | infinity | 0.12 | 1.4431 / 49 | element 4 |
| 9 | 0.9356 | 0.6128 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.02957 | -1.1548E-01 | 4.79491E-01 | -7.4092E-01 |
| 5 | -448.302 | -6.618E-02 | 2.3534E-02 | 8.10364E-01 |
| 6 | -13.8888 | -1.0074E-01 | -8.416E-01 | 1.02912E-01 |
| 9 | -9.05891 | 9.4994E-02 | -4.8042E-01 | 1.95362E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.084 | mm | 0.00834 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
