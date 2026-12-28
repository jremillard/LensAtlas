# Miniature camera lens, 4 elements, 3.526 mm, f/2.4

- lens: US8508865B2/table-1
- source: US8508865B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.526
- f_number: 2.4
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Japan R D Center from the patent "Imaging lens". It has
4 elements and 8 aspheric surfaces. The focal length is 3.526 mm at f/2.4, with a half field of 32.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.612 | 0.584 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -6.718 | 0.06 | air | 2 in the patent, asphere |
| 4 | 34.776 | 0.33 | 1.64 / 23.4 | 3 in the patent, element 2, asphere |
| 5 | 2.369 | 0.804 | air | 4 in the patent, asphere |
| 6 | -2.309 | 0.586 | 1.544 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.845 | 0.093 | air | 6 in the patent, asphere |
| 8 | 3.264 | 0.403 | 1.544 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.858 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 0.641 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.87753 | 2.3787E-03 | -2.0823E-03 | -3.288E-02 | -1.4124E-02 | 0 |
| 3 | -260.49 | -4.5064E-02 | -1.1565E-01 | 1.9068E-01 | -7.3006E-02 | 0 |
| 4 | 0 | 8.468E-02 | -3.1523E-01 | 5.0741E-01 | -1.7976E-01 | 0 |
| 5 | 4.6525 | 2.974E-02 | -1.3924E-01 | 1.5978E-01 | -4.2234E-02 | 0 |
| 6 | -1.1331 | 2.3652E-02 | -1.228E-01 | 1.1539E-01 | -7.378E-02 | 2.6379E-02 |
| 7 | -3.9393 | -1.2801E-01 | 3.1006E-02 | -3.6571E-03 | 2.0234E-02 | -4.7615E-03 |
| 8 | 0.51145 | -2.088E-01 | 6.7472E-02 | 5.9491E-03 | -8.0924E-03 | 1.2442E-03 |
| 9 | -6.0999 | -1.2662E-01 | 5.1293E-02 | -1.6832E-02 | 3.4268E-03 | -3.3912E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.526 | mm | 0.0141 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
