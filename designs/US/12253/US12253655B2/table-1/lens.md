# Miniature camera lens, 5 elements, 7.45 mm, f/2.44

- lens: US12253655B2/table-1
- source: US12253655B2
- example: Table 1a, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.45
- f_number: 2.44
- half_field_deg: 15.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.45
mm at f/2.44, with a half field of 15.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.723 behind surface 1, as printed in the patent.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 15.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.839 | 1.215 | 1.54 / 56.11 | element 1, asphere |
| 2 | -42.581 | 0.05 | air | asphere |
| 3 | 10.971 | 0.242 | 1.66 / 20.38 | element 2, asphere |
| 4 | 3.041 | 1.549 | air | asphere |
| 5 | -5.647 | 0.264 | 1.54 / 56.11 | element 3, asphere |
| 6 | 15.531 | 1.196 | air | asphere |
| 7 | -3.896 | 0.62 | 1.66 / 20.38 | element 4, asphere |
| 8 | -2.180 | 0.071 | air | asphere |
| 9 | -1.544 | 0.384 | 1.54 / 56.11 | element 5, asphere |
| 10 | -2.717 | 0.355 | air | asphere |
| 11 | infinity | 0.11 | air |  |
| 12 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.832 | 3.487E-02 | -9.9E-03 | 3.075E-02 | -5.322E-02 | 5.638E-02 | -3.661E-02 | 1.412E-02 | -2.96E-03 | 2.5E-04 |
| 2 | 1.7 | -1.524E-01 | 4.125E-01 | -5.156E-01 | 3.029E-01 | 4.75E-03 | -1.264E-01 | 8.044E-02 | -2.201E-02 | 2.33E-03 |
| 3 | -8.333 | -1.752E-01 | 4.285E-01 | -3.103E-01 | -3.492E-01 | 9.765E-01 | -9.441E-01 | 4.765E-01 | -1.247E-01 | 1.334E-02 |
| 4 | -3.176 | -2.762E-02 | 1.335E-01 | -3.617E-02 | -1.321E-01 | -3.469E-02 | 5.911E-01 | -8.19E-01 | 4.669E-01 | -9.936E-02 |
| 5 | 1.7 | 6.51E-03 | -1.392E-01 | 7.19E-01 | -2.324E+00 | 4.46E+00 | -5.272E+00 | 3.687E+00 | -1.374E+00 | 2.041E-01 |
| 6 | -68.9 | 6.766E-02 | -1.346E-01 | 6.933E-01 | -1.927E+00 | 3.211E+00 | -3.315E+00 | 2.056E+00 | -6.973E-01 | 9.884E-02 |
| 7 | -3.247 | -4.579E-02 | 6.882E-02 | -5.229E-02 | 1.757E-02 | -7.66E-03 | 1.484E-02 | -1.152E-02 | 3.59E-03 | -4E-04 |
| 8 | -1.864 | 2.071E-02 | 3.011E-02 | -1.352E-01 | 1.542E-01 | -1.096E-01 | 5.712E-02 | -1.974E-02 | 3.79E-03 | -3E-04 |
| 9 | -2.026 | 2.419E-01 | -2.527E-01 | 1.145E-02 | 1.493E-01 | -1.264E-01 | 5.343E-02 | -1.308E-02 | 1.78E-03 | -1E-04 |
| 10 | -1.698 | 1.738E-01 | -1.95E-01 | 4.966E-02 | 6.214E-02 | -6.31E-02 | 2.644E-02 | -5.96E-03 | 7.1E-04 | -4E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.45 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.11 the focal length is
  7.455 mm and the rays meet; with the printed ones it is 7.589 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 75 percent of the aperture meet within 3.8 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
