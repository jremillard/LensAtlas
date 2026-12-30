# Miniature camera lens, 6 elements, 7.5 mm, f/2.44

- lens: US12276864B2/table-15
- source: US12276864B2
- example: Table 8a, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 2.44
- half_field_deg: 14.98
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 6 elements and 12 aspheric surfaces. The focal length is 7.5 mm
at f/2.44, with a half field of 14.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.726 behind surface 1, as printed in the patent.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 14.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.865 | 1.239 | 1.54 / 56.14 | element 1, asphere |
| 2 | -21.523 | 0.093 | air | asphere |
| 3 | -1000.000 | 0.23 | 1.66 / 20.35 | element 2, asphere |
| 4 | 5.043 | 0.237 | air | asphere |
| 5 | 10.478 | 0.23 | 1.64 / 23.54 | element 3, asphere |
| 6 | 6.432 | 1.154 | air | asphere |
| 7 | 20.415 | 0.318 | 1.54 / 56.14 | element 4, asphere |
| 8 | 2.524 | 1.013 | air | asphere |
| 9 | -7.599 | 0.612 | 1.64 / 23.54 | element 5, asphere |
| 10 | -4.701 | 0.047 | air | asphere |
| 11 | -6.973 | 0.387 | 1.54 / 56.14 | element 6, asphere |
| 12 | -16.581 | 0.38 | air | asphere |
| 13 | infinity | 0.11 | air |  |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.761 | 3.395E-02 | -1.105E-02 | 3.39E-02 | -5.598E-02 | 5.837E-02 | -3.817E-02 | 1.519E-02 | -3.36E-03 | 3.1E-04 |
| 2 | -8.3 | -1.112E-01 | 2.928E-01 | -4.465E-01 | 5.126E-01 | -4.341E-01 | 2.471E-01 | -8.749E-02 | 1.731E-02 | -1.46E-03 |
| 3 | -14.48 | -1.962E-01 | 5.423E-01 | -8.739E-01 | 1.069E+00 | -9.498E-01 | 5.525E-01 | -1.894E-01 | 3.301E-02 | -2.01E-03 |
| 4 | 5.517 | -1.258E-01 | 4.581E-01 | -1.167E+00 | 2.55E+00 | -4.033E+00 | 4.348E+00 | -3.068E+00 | 1.282E+00 | -2.386E-01 |
| 5 | -14.48 | -5.96E-02 | 1.886E-01 | -7.106E-01 | 1.984E+00 | -3.337E+00 | 3.465E+00 | -2.275E+00 | 9.028E-01 | -1.698E-01 |
| 6 | -13.13 | -5.014E-02 | 1.372E-01 | -4.954E-01 | 1.344E+00 | -2.008E+00 | 1.52E+00 | -3.998E-01 | -1.301E-01 | 7.019E-02 |
| 7 | -8.059 | -2.91E-01 | 2.691E-02 | 8.283E-01 | -3.073E+00 | 6.655E+00 | -8.803E+00 | 6.84E+00 | -2.845E+00 | 4.782E-01 |
| 8 | -8.407 | -2.035E-01 | 1.837E-01 | 6.819E-02 | -5.157E-01 | 1.135E+00 | -1.412E+00 | 1.021E+00 | -4.057E-01 | 6.916E-02 |
| 9 | 0.3466 | -3.125E-02 | 6.92E-03 | 6.165E-02 | -2.262E-01 | 3.098E-01 | -2.266E-01 | 9.77E-02 | -2.383E-02 | 2.54E-03 |
| 10 | 0.4897 | -8.946E-02 | 1.695E-02 | 1.586E-01 | -4.225E-01 | 4.71E-01 | -2.842E-01 | 9.907E-02 | -1.902E-02 | 1.57E-03 |
| 11 | 3.267 | -1.689E-01 | 1.108E-01 | -1.871E-01 | 2.304E-01 | -1.496E-01 | 5.928E-02 | -1.568E-02 | 2.65E-03 | -2.1E-04 |
| 12 | -0.3336 | -1.107E-01 | 9.094E-02 | -2.477E-01 | 3.717E-01 | -2.895E-01 | 1.298E-01 | -3.421E-02 | 4.95E-03 | -3E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.231 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.14, 1.639 for 1.64 /
  23.54, 1.661 for 1.66 / 20.35 the focal length is 7.509 mm and the rays meet; with the printed
  ones it is 7.672 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
- Rays in the inner 75 percent of the aperture meet within 6.5 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
