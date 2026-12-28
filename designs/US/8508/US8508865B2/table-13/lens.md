# Miniature camera lens, 4 elements, 3.761 mm, f/2.5

- lens: US8508865B2/table-13
- source: US8508865B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.761
- f_number: 2.5
- half_field_deg: 31.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Japan R D Center from the patent "Imaging lens". It has
4 elements and 8 aspheric surfaces. The focal length is 3.761 mm at f/2.5, with a half field of
31.25 degrees.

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
- Half field: 31.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.68 | 0.617 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -6.999 | 0.04 | air | 2 in the patent, asphere |
| 4 | 6.141 | 0.3 | 1.64 / 23.4 | 3 in the patent, element 2, asphere |
| 5 | 1.981 | 0.925 | air | 4 in the patent, asphere |
| 6 | -2.186 | 0.563 | 1.544 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.855 | 0.113 | air | 6 in the patent, asphere |
| 8 | 3.87 | 0.379 | 1.544 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.845 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 0.613 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.0791 | -1.0449E-02 | -1.4728E-02 | -8.19E-02 | -2.1841E-02 | 0 |
| 3 | -362.19 | -1.0333E-01 | -1.6554E-01 | 1.9559E-01 | -1.1266E-01 | 0 |
| 4 | 0 | 7.3115E-02 | -3.4325E-01 | 4.4752E-01 | -1.5114E-01 | 0 |
| 5 | 2.2414 | 4.6895E-02 | -1.2397E-01 | 1.2864E-01 | -3.7455E-02 | 0 |
| 6 | -0.82612 | 1.9291E-02 | -1.1704E-01 | 1.2465E-01 | -6.8965E-02 | 1.171E-02 |
| 7 | -4.2024 | -1.2047E-01 | 3.287E-02 | -3.2419E-03 | 2.0755E-02 | -6.9888E-03 |
| 8 | 0.71285 | -2.0864E-01 | 6.6366E-02 | 5.5455E-03 | -8.1191E-03 | 1.1983E-03 |
| 9 | -6.3027 | -1.2492E-01 | 5.0391E-02 | -1.7038E-02 | 3.5303E-03 | -4.0044E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.761 | mm | 0.015 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
