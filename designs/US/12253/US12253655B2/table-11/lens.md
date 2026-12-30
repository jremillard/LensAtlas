# Miniature camera lens, 5 elements, 7.12 mm, f/2.2

- lens: US12253655B2/table-11
- source: US12253655B2
- example: Table 6a, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.12
- f_number: 2.2
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.12
mm at f/2.2, with a half field of 16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.622 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.838 | 1.194 | 1.54 / 56.11 | element 1, asphere |
| 2 | -30.912 | 0.1 | air | asphere |
| 3 | 13.820 | 0.25 | 1.66 / 20.38 | element 2, asphere |
| 4 | 3.039 | 1.454 | air | asphere |
| 5 | -3.717 | 0.286 | 1.54 / 56.11 | element 3, asphere |
| 6 | -13.602 | 1.04 | air | asphere |
| 7 | -4.206 | 0.673 | 1.66 / 20.38 | element 4, asphere |
| 8 | -2.223 | 0.181 | air | asphere |
| 9 | -1.858 | 0.402 | 1.54 / 56.11 | element 5, asphere |
| 10 | -4.295 | 0.365 | air | asphere |
| 11 | infinity | 0.11 | air |  |
| 12 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.836 | 3.403E-02 | -4.62E-03 | 1.429E-02 | -2.461E-02 | 2.814E-02 | -2.067E-02 | 9.26E-03 | -2.3E-03 | 2.4E-04 |
| 2 | -99 | -1.033E-01 | 2.171E-01 | -1.575E-01 | -8.539E-02 | 2.858E-01 | -2.752E-01 | 1.394E-01 | -3.746E-02 | 4.23E-03 |
| 3 | -14.72 | -1.602E-01 | 3.275E-01 | -7.152E-02 | -6.963E-01 | 1.386E+00 | -1.339E+00 | 7.339E-01 | -2.187E-01 | 2.763E-02 |
| 4 | -3.497 | -5.053E-02 | 1.691E-01 | 7.28E-03 | -3.005E-01 | 3.859E-02 | 9.784E-01 | -1.562E+00 | 1.005E+00 | -2.427E-01 |
| 5 | -2.347 | -2.593E-02 | 3.578E-02 | 6.29E-03 | -2.847E-01 | 8.831E-01 | -1.465E+00 | 1.311E+00 | -5.899E-01 | 1.039E-01 |
| 6 | -99 | 2.564E-02 | 4.207E-02 | 1.071E-02 | -1.457E-01 | 3.336E-01 | -4.59E-01 | 3.544E-01 | -1.389E-01 | 2.144E-02 |
| 7 | -0.2986 | -2.067E-02 | 4.781E-02 | -1.185E-01 | 2.03E-01 | -2.174E-01 | 1.472E-01 | -6.125E-02 | 1.416E-02 | -1.38E-03 |
| 8 | -1.913 | 3.91E-02 | 6.69E-03 | -2.199E-01 | 3.529E-01 | -2.799E-01 | 1.314E-01 | -3.727E-02 | 5.94E-03 | -4.1E-04 |
| 9 | -2.099 | 2.205E-01 | -1.752E-01 | -1.833E-01 | 4.162E-01 | -3.269E-01 | 1.4E-01 | -3.467E-02 | 4.67E-03 | -2.7E-04 |
| 10 | -1.624 | 1.47E-01 | -1.433E-01 | 2.892E-02 | 3.789E-02 | -3.305E-02 | 1.227E-02 | -2.48E-03 | 2.7E-04 | -1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.12 | mm | 0.144 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.11 the focal length is
  7.125 mm and the rays meet; with the printed ones it is 7.253 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 75 percent of the aperture meet within 4.5 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
