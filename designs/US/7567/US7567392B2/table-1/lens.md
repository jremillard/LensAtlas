# Miniature camera lens, 3 elements, 5.21 mm, f/2.8

- lens: US7567392B2/table-1
- source: US7567392B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.21
- f_number: 2.8
- half_field_deg: 31.36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Image capture lens and image capture
apparatus". It has 3 elements and 6 aspheric surfaces. The focal length is 5.21 mm at f/2.8, with a
half field of 31.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.957 | 1.14 | 1.583 / 59.5 | element 1, asphere |
| 2 | 5.652 | 0.32 | air | asphere |
| 3 | infinity | 0.78 | air | stop |
| 4 | -1.345 | 0.8 | 1.821 / 24.1 | element 2, asphere |
| 5 | -1.83 | 0.12 | air | asphere |
| 6 | 3.989 | 1.56 | 1.53 / 55.8 | element 3, asphere |
| 7 | 5.039 | 1.22 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.7703 | 1.364E-02 | 1.633E-03 | 1.275E-03 | -3.069E-04 | 0 | 0 |
| 2 | 20.9484 | -1.52E-02 | -9.725E-03 | 4.909E-03 | -7.542E-03 | 0 | 0 |
| 4 | -0.8811 | -1.79E-02 | -5.284E-02 | 1.207E-01 | -2.523E-01 | 2.672E-01 | -1.245E-01 |
| 5 | 0.2491 | -1.891E-02 | 4.271E-02 | -1.483E-02 | 4.421E-03 | 0 | 0 |
| 6 | -51.7785 | -9.479E-03 | 4.576E-03 | -5.753E-04 | 2.747E-05 | 0 | 0 |
| 7 | -21.2052 | -1.964E-02 | 9.486E-04 | 6.228E-05 | -1.252E-06 | 0 | 0 |

| surface | A16 | A18 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | -2.727E-02 | 3.67E-02 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.21 | mm | 0.0208 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
