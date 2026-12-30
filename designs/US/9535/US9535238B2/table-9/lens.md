# Miniature camera lens, 5 elements, 4 mm

- lens: US9535238B2/table-9
- source: US9535238B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
8 aspheric surfaces. The focal length is 4 mm.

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
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6039 | 0.6453 | 1.5386 / 56.1 | element 1, asphere |
| 2 | -21.4525 | 0.0577 | air | asphere |
| 3 | 6.1999 | 0.29 | 1.6242 / 25.4 | element 2 |
| 4 | 1.9099 | 0.3488 | air | asphere |
| 5 | 13.9028 | 0.441 | 1.5386 / 56.1 | element 3, asphere |
| 6 | -24.9881 | 0.307 | air | asphere |
| 7 | -1.6946 | 0.4923 | 1.5386 / 56.1 | element 4 |
| 8 | -0.9116 | 0.2312 | air | asphere |
| 9 | 19.7484 | 0.587 | 1.5386 / 56.1 | element 5, asphere |
| 10 | 1.1760 | 0.659 | air | asphere |
| 11 | infinity | 0.3 | 1.5201 / 64.0 | filter or cover glass |
| 12 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3.2651E-01 |
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3E+00 |
| 4 | -0.39589 | -5.7788E-02 | 2.1259E-01 | -1.9955E-01 | 2.0745E-02 | 1.8085E-01 | -1.0399E-01 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3.8876E-02 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 7E+00 |
| 8 | -3.8097 | -1.5947E-01 | 1.1578E-01 | -6.225E-04 | -1.4136E-02 | 6.1199E-03 | 1.7114E-03 | -1.343E-03 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7.37E-07 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.53 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
