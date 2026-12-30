# Miniature camera lens, 6 elements, 7.5 mm, f/2.44

- lens: US12276864B2/table-9
- source: US12276864B2
- example: Table 5a, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 2.44
- half_field_deg: 15.005
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 6 elements and 12 aspheric surfaces. The focal length is 7.5 mm
at f/2.44, with a half field of 15.005 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.73 behind surface 1, as printed in the patent.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 15.005 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.872 | 1.236 | 1.54 / 56.14 | element 1, asphere |
| 2 | -15.759 | 0.03 | air | asphere |
| 3 | 12.359 | 0.23 | 1.66 / 20.35 | element 2, asphere |
| 4 | 3.738 | 0.247 | air | asphere |
| 5 | 7.583 | 0.232 | 1.64 / 23.54 | element 3, asphere |
| 6 | 4.296 | 1.106 | air | asphere |
| 7 | 13.527 | 0.331 | 1.54 / 56.14 | element 4, asphere |
| 8 | 2.653 | 1.074 | air | asphere |
| 9 | -4.500 | 0.566 | 1.64 / 23.54 | element 5, asphere |
| 10 | -5.014 | 0.03 | air | asphere |
| 11 | 800.000 | 0.44 | 1.54 / 56.14 | element 6, asphere |
| 12 | -353.446 | 0.418 | air | asphere |
| 13 | infinity | 0.11 | air |  |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.723 | 3.371E-02 | -1.144E-02 | 3.52E-02 | -5.787E-02 | 5.995E-02 | -3.889E-02 | 1.533E-02 | -3.36E-03 | 3.1E-04 |
| 2 | -8.3 | -1.055E-01 | 3.401E-01 | -6.002E-01 | 7.392E-01 | -6.347E-01 | 3.623E-01 | -1.297E-01 | 2.628E-02 | -2.29E-03 |
| 3 | -14.48 | -1.386E-01 | 3.603E-01 | -6.023E-01 | 7.58E-01 | -6.569E-01 | 3.577E-01 | -1.092E-01 | 1.469E-02 | -2E-04 |
| 4 | 4.686 | -7.124E-02 | 2.262E-01 | -8.14E-01 | 2.359E+00 | -4.39E+00 | 5.286E+00 | -3.991E+00 | 1.721E+00 | -3.233E-01 |
| 5 | 2.162 | -8.936E-02 | 2.603E-01 | -9.441E-01 | 2.823E+00 | -5.317E+00 | 6.365E+00 | -4.758E+00 | 2.037E+00 | -3.85E-01 |
| 6 | -13.13 | -7.935E-02 | 2.191E-01 | -7.05E-01 | 2.049E+00 | -3.751E+00 | 4.213E+00 | -2.831E+00 | 1.031E+00 | -1.571E-01 |
| 7 | -8.3 | -2.338E-01 | 2.901E-02 | 4.857E-01 | -1.58E+00 | 3.095E+00 | -3.756E+00 | 2.604E+00 | -9.083E-01 | 1.073E-01 |
| 8 | -6.777 | -1.45E-01 | 1.251E-01 | 7.948E-02 | -2.733E-01 | 3.996E-01 | -3.248E-01 | 1.121E-01 | 1.07E-03 | -6.27E-03 |
| 9 | -11.92 | -2.5E-04 | -4.543E-02 | 7.914E-02 | -1.202E-01 | 9.38E-02 | -3.156E-02 | 2.84E-03 | 3.2E-04 | 1E-05 |
| 10 | 1.643 | 5.441E-02 | -3.89E-01 | 6.283E-01 | -6.779E-01 | 4.9E-01 | -2.248E-01 | 6.322E-02 | -1.015E-02 | 7.3E-04 |
| 11 | -12.15 | -4.534E-02 | -3.282E-01 | 3.407E-01 | -1.49E-01 | 4.965E-02 | -2.072E-02 | 6.95E-03 | -1.2E-03 | 8E-05 |
| 12 | -11.38 | -1.179E-01 | 7.702E-02 | -2.315E-01 | 3.475E-01 | -2.613E-01 | 1.123E-01 | -2.835E-02 | 3.93E-03 | -2.3E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.229 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.14, 1.639 for 1.64 /
  23.54, 1.661 for 1.66 / 20.35 the focal length is 7.494 mm and the rays meet; with the printed
  ones it is 7.67 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 9.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
