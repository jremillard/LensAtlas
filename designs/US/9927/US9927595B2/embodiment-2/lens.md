# Miniature camera lens, 5 elements, 2.705 mm, f/2.4

- lens: US9927595B2/embodiment-2
- source: US9927595B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.705
- f_number: 2.4
- half_field_deg: 39.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.705 mm at f/2.4, with a half field of
39.75 degrees.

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
- Half field: 39.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.64534 | 0.412 | 1.544 / 56.1 | element 1, asphere |
| 2 | -4.36832 | 0.02 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 3.75734 | 0.25 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.24618 | 0.193 | air | asphere |
| 6 | 4.83745 | 0.341 | 1.544 / 56.1 | element 3, asphere |
| 7 | -11.62055 | 0.374 | air | asphere |
| 8 | -2.83375 | 0.522 | 1.544 / 56.1 | element 4, asphere |
| 9 | -0.77039 | 0.269 | air | asphere |
| 10 | -10.32207 | 0.282 | 1.582 / 30.2 | element 5, asphere |
| 11 | 0.9392 | 0.392 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.614651 | -2.29763E-02 | -9.96599E-02 | 2.01278E-01 | 6.26564E-02 | -1.04099E+00 | 6.56942E-01 | 4.06723E-01 |
| 2 | -10.1947 | 1.12813E-01 | 4.82773E-02 | -5.75762E-01 | 4.24667E-01 | 0 | 0 | 0 |
| 4 | -64.3059 | 3.79871E-02 | 6.55759E-01 | -2.09134E+00 | 1.98788E+00 | -2.67839E-01 | 0 | 0 |
| 5 | -6.95577 | 4.11617E-02 | 5.34889E-01 | -1.25159E+00 | 5.6654E-01 | 1.52614E+00 | -2.08532E+00 | 7.23775E-01 |
| 6 | -64.0861 | -1.45374E-01 | 1.56716E-01 | -7.31959E-03 | 2.91793E-01 | 5.34039E-01 | -5.0984E-01 | -8.11985E-02 |
| 7 | 1.31796 | -1.26255E-01 | -1.49662E-04 | -1.76801E-01 | 2.12939E-01 | 4.50804E-01 | -3.38145E-01 | 5.57866E-01 |
| 8 | 0 | 2.6151E-03 | -1.92567E-02 | 4.53813E-02 | -1.52941E-01 | -4.0168E-04 | 7.63292E-02 | -3.79447E-03 |
| 9 | -3.85077 | -1.77657E-01 | 3.00274E-01 | -1.50293E-01 | 5.0068E-03 | 2.11035E-02 | -2.54587E-03 | -3.53596E-03 |
| 10 | 0 | -1.28122E-01 | 3.95387E-02 | 2.70178E-03 | -1.41665E-03 | -5.22446E-05 | 4.54774E-05 | -2.29767E-05 |
| 11 | -7.97329 | -1.19704E-01 | 4.71374E-02 | -1.69479E-02 | 2.72905E-03 | -1.3164E-04 | -2.17543E-06 | 7.96183E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.705 | mm | 0.0108 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1, 5, 6, 7, 8, 9, 10 and 11 were missing or had been read wrongly.
