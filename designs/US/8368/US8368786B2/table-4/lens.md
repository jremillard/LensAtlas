# Miniature camera lens, 5 elements, 3 mm

- lens: US8368786B2/table-4
- source: US8368786B2
- example: Table 3, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens including at
least one lens block wherein a lens portion or lens portions are formed on a lens substrate, image
pickup device, digital apparatus and manufacturing method of image pickup lens". It has 5 elements
and 4 aspheric surfaces. The focal length is 3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.881 | 0.28 | 1.52000 / 55.00 | element 1, asphere |
| 2 | infinity | 0.3 | 1.52000 / 64.00 | element 2, stop |
| 3 | infinity | 0.08 | 1.57000 / 34.00 | element 3 |
| 4 | 1.642 | 0.874 | air | asphere |
| 5 | 3.496 | 0.108 | 1.57000 / 34.00 | element 4, asphere |
| 6 | infinity | 0.5 | 1.52000 / 64.00 | filter or cover glass |
| 7 | infinity | 0.175 | 1.57000 / 34.00 | element 5 |
| 8 | 2.298 | 0.401 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.14 | filter or cover glass |
| 10 | infinity | 0.002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.37084 | 4.7596E-02 | 1.0306E+00 | -5.8738E+00 | 2.1133E+01 | -4.5409E+01 | 5.6652E+01 | 4E+00 | 6.57E+01 | -3.2906E+02 |
| 4 | 4.5387 | 1.0291E-02 | 3.3694E+00 | -2.2397E+01 | 5.8509E+01 | 0 | 0 | 0 | 0 | 0 |
| 5 | -147.55 | 7.7521E-03 | -5.7401E-01 | 9.6302E-01 | -7.0437E-01 | 9.8465E-02 | -1.602E-02 | 6.4661E-02 | 6.175E-02 | -4.4763E-02 |
| 8 | -12.524 | -6.1843E-02 | -6.0965E-02 | 4.3801E-02 | -4.0477E-03 | -8.4558E-03 | 2.3313E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.601 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
