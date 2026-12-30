# Miniature camera lens, 6 elements, 5.02 mm, f/1.97

- lens: US11740433B2/table-5
- source: US11740433B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.02
- f_number: 1.97
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 5.02 mm at f/1.97, with a half field of 34.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 1.97 (focal length divided by entrance pupil diameter).
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.238 | 0.543 | 1.5348 / 55.7 | element 1, asphere |
| 2 | -49.092 | 0.199 | air | asphere |
| 3 | -7.363 | 0.648 | 1.5348 / 55.7 | element 2, asphere |
| 4 | -2.964 | 0.102 | air | asphere |
| 5 | -44.861 | 0.241 | 1.6503 / 21.5 | element 3, asphere |
| 6 | 3.630 | 0.526 | air | asphere |
| 7 | -4.221 | 0.507 | 1.6142 / 25.6 | element 4, asphere |
| 8 | -3.270 | 0.36 | air | asphere |
| 9 | 2.470 | 0.632 | 1.5348 / 55.7 | element 5, asphere |
| 10 | 2.536 | 0.515 | air | asphere |
| 11 | -2.872 | 0.632 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -19.750 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 | filter or cover glass |
| 14 | infinity | 0.589 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.872E-02 | 5.81E-03 | -7.546E-02 | 1.114E-01 | -1.197E-01 | 6.404E-02 | -1.292E-02 |
| 2 | 0 | -2.332E-02 | -1.97E-02 | -8.639E-03 | 2.121E-02 | -2.367E-02 | 1.55E-02 | -4.017E-03 |
| 3 | 0 | 4.465E-02 | -6.59E-03 | 1.054E-02 | -1.721E-04 | 1.77E-02 | -1.531E-02 | 3.327E-03 |
| 4 | 0 | 4.829E-02 | -7.147E-02 | 8.883E-02 | -9.111E-02 | 5.869E-02 | -1.865E-02 | 2.218E-03 |
| 5 | 0 | -1.808E-01 | 4.898E-02 | -3.577E-02 | 4.245E-02 | -1.596E-02 | 3.539E-03 | -6.353E-04 |
| 6 | 0 | -1.713E-01 | 9.174E-02 | -5.773E-02 | 2.435E-02 | 3.641E-03 | -7.007E-03 | 2.033E-03 |
| 7 | 0 | 3.805E-02 | -6.926E-02 | 9.963E-02 | -1.215E-01 | 6.509E-02 | -1.81E-02 | 1.056E-03 |
| 8 | 0 | -7.863E-02 | 8.382E-02 | -4.335E-02 | 1.588E-03 | 8.1E-03 | -5.489E-03 | 1.314E-03 |
| 9 | 0 | -2.269E-01 | 9.307E-02 | -4.732E-02 | 1.905E-02 | -5.908E-03 | 8.398E-04 | -4.881E-06 |
| 10 | 0 | -1.46E-01 | 3.083E-02 | -6.181E-03 | 3.532E-04 | 1.673E-04 | -2.864E-05 | 9.672E-07 |
| 11 | 0 | -2.305E-02 | 5.205E-03 | 6.072E-04 | 6.299E-06 | -2.724E-05 | 2.324E-06 | -1.965E-08 |
| 12 | 0 | -2.737E-02 | 9.732E-03 | -1.593E-03 | 5.875E-05 | 9.749E-06 | -1.08E-06 | 3.212E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.02 | mm | 0.0201 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
