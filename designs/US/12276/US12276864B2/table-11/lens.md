# Miniature camera lens, 6 elements, 7.5 mm, f/2.44

- lens: US12276864B2/table-11
- source: US12276864B2
- example: Table 6a, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 2.44
- half_field_deg: 14.985
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 6 elements and 12 aspheric surfaces. The focal length is 7.5 mm
at f/2.44, with a half field of 14.985 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.729 behind surface 1, as printed in the patent.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 14.985 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.871 | 1.238 | 1.54 / 56.14 | element 1, asphere |
| 2 | -14.815 | 0.03 | air | asphere |
| 3 | 11.778 | 0.23 | 1.66 / 20.35 | element 2, asphere |
| 4 | 3.686 | 0.252 | air | asphere |
| 5 | 7.960 | 0.23 | 1.64 / 23.54 | element 3, asphere |
| 6 | 4.278 | 1.152 | air | asphere |
| 7 | 20.307 | 0.325 | 1.54 / 56.14 | element 4, asphere |
| 8 | 2.528 | 1.037 | air | asphere |
| 9 | -41.615 | 0.597 | 1.64 / 23.54 | element 5, asphere |
| 10 | 996.000 | 0.08 | air | asphere |
| 11 | 377.713 | 0.389 | 1.54 / 56.14 | element 6, asphere |
| 12 | -18.083 | 0.38 | air | asphere |
| 13 | infinity | 0.11 | air |  |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.726 | 3.389E-02 | -1.178E-02 | 3.45E-02 | -5.491E-02 | 5.526E-02 | -3.495E-02 | 1.348E-02 | -2.9E-03 | 2.6E-04 |
| 2 | -6.202 | -1.059E-01 | 3.568E-01 | -6.566E-01 | 8.226E-01 | -7.042E-01 | 3.969E-01 | -1.398E-01 | 2.781E-02 | -2.38E-03 |
| 3 | -12.81 | -1.463E-01 | 4.043E-01 | -6.865E-01 | 8.183E-01 | -6.284E-01 | 2.706E-01 | -4.208E-02 | -8.81E-03 | 3.01E-03 |
| 4 | 4.668 | -8.975E-02 | 2.949E-01 | -9.015E-01 | 2.376E+00 | -4.292E+00 | 5.166E+00 | -3.953E+00 | 1.732E+00 | -3.289E-01 |
| 5 | 1.053 | -1.171E-01 | 3.614E-01 | -1.111E+00 | 2.983E+00 | -5.374E+00 | 6.31E+00 | -4.695E+00 | 2.016E+00 | -3.823E-01 |
| 6 | -13.13 | -1.012E-01 | 3.201E-01 | -1.006E+00 | 2.747E+00 | -4.97E+00 | 5.712E+00 | -4.051E+00 | 1.62E+00 | -2.817E-01 |
| 7 | -7.086 | -3.1E-01 | 8.096E-02 | 7.476E-01 | -3.118E+00 | 7.309E+00 | -1.049E+01 | 8.995E+00 | -4.246E+00 | 8.482E-01 |
| 8 | -8.407 | -2.275E-01 | 2.677E-01 | -1.816E-01 | 1.012E-01 | 5.636E-02 | -1.85E-01 | 1.626E-01 | -7.265E-02 | 1.466E-02 |
| 9 | -12.58 | -6.822E-02 | 8.695E-02 | -1.756E-01 | 2.248E-01 | -2.067E-01 | 1.319E-01 | -5.105E-02 | 1.034E-02 | -8.1E-04 |
| 10 | -12.31 | -1.83E-01 | 1.874E-01 | -2.058E-01 | 8.817E-02 | 2.223E-02 | -3.813E-02 | 1.719E-02 | -3.84E-03 | 3.6E-04 |
| 11 | -12.15 | -2.244E-01 | 1.634E-01 | -2.43E-01 | 2.727E-01 | -1.687E-01 | 6.348E-02 | -1.544E-02 | 2.32E-03 | -1.6E-04 |
| 12 | 5.462 | -9.558E-02 | 3.976E-02 | -1.424E-01 | 2.501E-01 | -2.014E-01 | 8.957E-02 | -2.301E-02 | 3.22E-03 | -1.9E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.229 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.14, 1.639 for 1.64 /
  23.54, 1.661 for 1.66 / 20.35 the focal length is 7.493 mm and the rays meet; with the printed
  ones it is 7.671 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 11 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
