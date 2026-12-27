# Miniature camera lens, 6 elements, 4 mm, f/1.8

- lens: US10310222B2/table-6
- source: US10310222B2
- example: Table 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.8
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple, Inc. from the patent "Imaging lens system". It has 6 elements and
12 aspheric surfaces. The focal length is 4 mm at f/1.8, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2832 | air | stop |
| 2 | infinity | -0.2832 | air |  |
| 3 | 2.265 | 0.5521 | 1.545 / 56 | element 1, asphere |
| 4 | 6.3335 | 0.3119 | air | asphere |
| 5 | 3.5188 | 0.254 | 1.661 / 20.4 | element 2, asphere |
| 6 | 1.9758 | 0.178 | air | asphere |
| 7 | 4.0656 | 0.6328 | 1.545 / 56 | element 3, asphere |
| 8 | -10.412 | 0.4475 | air | asphere |
| 9 | -4.679 | 0.361 | 1.545 / 56 | element 4, asphere |
| 10 | 9.5854 | 0.1 | air | asphere |
| 11 | 1.4159 | 0.4835 | 1.545 / 56 | element 5, asphere |
| 12 | 5.1086 | 0.4939 | air | asphere |
| 13 | 1.6865 | 0.4519 | 1.545 / 56 | element 6, asphere |
| 14 | 1.0225 | 0.3216 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 5.89278E-03 | -1.90502E-02 | 5.97943E-02 | -9.04759E-02 | 7.69886E-02 | -3.35763E-02 | 5.47871E-03 |
| 4 | 0 | -2.20411E-02 | 5.8288E-04 | 3.39214E-02 | -5.18589E-02 | 3.10122E-02 | -8.24637E-03 | -6.55546E-04 |
| 5 | 0 | -2.06562E-01 | 1.29347E-01 | -5.67545E-02 | -8.94358E-03 | 1.36912E-02 | -2.54226E-03 | -2.50593E-03 |
| 6 | 0 | -2.21097E-01 | 1.37686E-01 | -6.73935E-02 | 1.37849E-02 | -1.26769E-03 | -7.14267E-04 | 3.06765E-04 |
| 7 | 0 | -2.50062E-02 | -2.56981E-02 | 2.22874E-02 | -1.27359E-02 | 6.82196E-04 | -6.16115E-04 | 5.10348E-04 |
| 8 | 0 | -1.12103E-02 | 5.35202E-03 | -3.18504E-02 | 2.80604E-02 | -1.61472E-02 | 4.04877E-03 | -2.58102E-04 |
| 9 | 0 | -7.29058E-02 | 1.34516E-01 | -1.89935E-01 | 1.6366E-01 | -7.75361E-02 | 1.83379E-02 | -1.35251E-03 |
| 10 | 0 | -4.01131E-01 | 3.67509E-01 | -2.64849E-01 | 1.31854E-01 | -3.37487E-02 | 1.9871E-03 | 8.19738E-04 |
| 11 | -1 | -1.34465E-01 | 8.9006E-02 | -7.98033E-02 | 2.01539E-02 | 1.0118E-02 | -7.6052E-03 | 1.70128E-03 |
| 12 | 0 | 1.98752E-01 | -1.63844E-01 | 2.88038E-02 | 1.96583E-02 | -1.39234E-02 | 3.98283E-03 | -6.0532E-04 |
| 13 | -1 | -3.26543E-01 | 7.09446E-02 | 7.92387E-02 | -8.71203E-02 | 4.10803E-02 | -1.08714E-02 | 1.66031E-03 |
| 14 | -1 | -4.16176E-01 | 2.54705E-01 | -1.21929E-01 | 4.22051E-02 | -1.0296E-02 | 1.72416E-03 | -1.87623E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -1.15668E-04 | 0 |
| 10 | -1.26619E-04 | 0 |
| 11 | -1.29099E-04 | 1.15562E-07 |
| 12 | 4.75729E-05 | -1.50456E-06 |
| 13 | -1.36542E-04 | 4.67408E-06 |
| 14 | 1.18634E-05 | -3.28857E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
