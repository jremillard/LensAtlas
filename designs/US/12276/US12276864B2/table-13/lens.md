# Miniature camera lens, 6 elements, 7.5 mm, f/2.44

- lens: US12276864B2/table-13
- source: US12276864B2
- example: Table 7a, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 2.44
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 6 elements and 12 aspheric surfaces. The focal length is 7.5 mm
at f/2.44, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.737 behind surface 1, as printed in the patent.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.855 | 1.21 | 1.54 / 56.14 | element 1, asphere |
| 2 | 994.000 | 0.03 | air | asphere |
| 3 | 9.375 | 0.23 | 1.66 / 20.35 | element 2, asphere |
| 4 | 3.489 | 0.262 | air | asphere |
| 5 | 6.627 | 0.23 | 1.64 / 23.54 | element 3, asphere |
| 6 | 4.766 | 1.248 | air | asphere |
| 7 | 7.385 | 0.329 | 1.54 / 56.14 | element 4, asphere |
| 8 | 2.249 | 1.017 | air | asphere |
| 9 | -5.708 | 0.601 | 1.64 / 23.54 | element 5, asphere |
| 10 | -4.088 | 0.03 | air | asphere |
| 11 | -8.233 | 0.372 | 1.54 / 56.14 | element 6, asphere |
| 12 | -36.045 | 0.38 | air | asphere |
| 13 | infinity | 0.11 | air |  |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.708 | 3.54E-02 | -1.586E-02 | 4.963E-02 | -8.328E-02 | 8.732E-02 | -5.733E-02 | 2.29E-02 | -5.09E-03 | 4.8E-04 |
| 2 | -8.3 | -1.279E-01 | 4.675E-01 | -1.023E+00 | 1.487E+00 | -1.406E+00 | 8.422E-01 | -3.079E-01 | 6.278E-02 | -5.48E-03 |
| 3 | -8.148 | -1.595E-01 | 5.207E-01 | -1.111E+00 | 1.607E+00 | -1.441E+00 | 7.594E-01 | -2.148E-01 | 2.503E-02 | 1E-04 |
| 4 | 4.367 | -8.842E-02 | 3.128E-01 | -1.06E+00 | 2.736E+00 | -4.69E+00 | 5.451E+00 | -4.107E+00 | 1.784E+00 | -3.358E-01 |
| 5 | -2.018 | -8.868E-02 | 2.726E-01 | -9.817E-01 | 2.751E+00 | -4.833E+00 | 5.502E+00 | -4.02E+00 | 1.713E+00 | -3.247E-01 |
| 6 | -7.313 | -7.176E-02 | 2.457E-01 | -8.655E-01 | 2.419E+00 | -4.152E+00 | 4.385E+00 | -2.809E+00 | 9.932E-01 | -1.487E-01 |
| 7 | -4.9 | -2.274E-01 | -7.6E-03 | 6.331E-01 | -2.144E+00 | 4.378E+00 | -5.536E+00 | 4.156E+00 | -1.691E+00 | 2.837E-01 |
| 8 | -8.399 | -1.266E-01 | 9.693E-02 | 2.64E-02 | -1.307E-01 | 2.458E-01 | -2.633E-01 | 1.519E-01 | -4.525E-02 | 5.63E-03 |
| 9 | -6.931 | -2.218E-02 | 7.78E-03 | 3.852E-02 | -1.618E-01 | 2.103E-01 | -1.413E-01 | 5.717E-02 | -1.377E-02 | 1.52E-03 |
| 10 | -1.017 | -6.39E-03 | -2.256E-01 | 5.482E-01 | -8.317E-01 | 7.549E-01 | -4.1E-01 | 1.328E-01 | -2.398E-02 | 1.87E-03 |
| 11 | 6.882 | -7.949E-02 | -1.658E-01 | 2.059E-01 | -1.417E-01 | 1.03E-01 | -5.713E-02 | 1.784E-02 | -2.72E-03 | 1.5E-04 |
| 12 | 8.617 | -1.125E-01 | 9.102E-02 | -2.842E-01 | 4.408E-01 | -3.479E-01 | 1.575E-01 | -4.181E-02 | 6.08E-03 | -3.8E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.234 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.14, 1.639 for 1.64 /
  23.54, 1.661 for 1.66 / 20.35 the focal length is 7.515 mm and the rays meet; with the printed
  ones it is 7.675 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
- Rays in the inner 75 percent of the aperture meet within 5.3 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
