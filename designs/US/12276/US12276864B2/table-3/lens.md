# Miniature camera lens, 6 elements, 7.5 mm, f/2.44

- lens: US12276864B2/table-3
- source: US12276864B2
- example: Table 2a, TABLE-US-00003 in text.md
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
- Stop: 0.741 behind surface 1, as printed in the patent.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.828 | 1.27 | 1.54 / 56.14 | element 1, asphere |
| 2 | -13.341 | 0.03 | air | asphere |
| 3 | 14.498 | 0.23 | 1.66 / 20.35 | element 2, asphere |
| 4 | 3.733 | 0.166 | air | asphere |
| 5 | 4.043 | 0.23 | 1.64 / 23.54 | element 3, asphere |
| 6 | 2.757 | 1.064 | air | asphere |
| 7 | -7.822 | 0.267 | 1.54 / 56.14 | element 4, asphere |
| 8 | 4.597 | 0.875 | air | asphere |
| 9 | -60.605 | 0.579 | 1.64 / 23.54 | element 5, asphere |
| 10 | -7.437 | 0.307 | air | asphere |
| 11 | -3.503 | 0.543 | 1.54 / 56.14 | element 6, asphere |
| 12 | -5.729 | 0.38 | air | asphere |
| 13 | infinity | 0.11 | air |  |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.73 | 3.554E-02 | -1.308E-02 | 3.68E-02 | -5.694E-02 | 5.587E-02 | -3.465E-02 | 1.32E-02 | -2.84E-03 | 2.6E-04 |
| 2 | -6.668 | -9.563E-02 | 2.552E-01 | -3.859E-01 | 4.447E-01 | -3.97E-01 | 2.482E-01 | -9.855E-02 | 2.202E-02 | -2.1E-03 |
| 3 | -11.18 | -8.302E-02 | 2.198E-01 | -4.885E-01 | 9.325E-01 | -1.226E+00 | 1.009E+00 | -4.921E-01 | 1.301E-01 | -1.437E-02 |
| 4 | 3.19 | -1.161E-02 | 2.245E-01 | -1.631E+00 | 5.124E+00 | -9.311E+00 | 1.051E+01 | -7.294E+00 | 2.882E+00 | -5.009E-01 |
| 5 | -13 | -7.157E-02 | 3.716E-01 | -2.113E+00 | 6.613E+00 | -1.231E+01 | 1.435E+01 | -1.029E+01 | 4.166E+00 | -7.364E-01 |
| 6 | -8.25 | -6.067E-02 | 3.861E-01 | -2.021E+00 | 7.226E+00 | -1.577E+01 | 2.169E+01 | -1.831E+01 | 8.668E+00 | -1.769E+00 |
| 7 | 10.09 | -1.073E-01 | 4.459E-02 | 7.128E-01 | -2.668E+00 | 5.491E+00 | -7.086E+00 | 5.57E+00 | -2.437E+00 | 4.52E-01 |
| 8 | -4.083 | -7.602E-02 | 1.731E-01 | 4.379E-02 | -3.959E-01 | 6.996E-01 | -6.911E-01 | 3.745E-01 | -1.03E-01 | 1.132E-02 |
| 9 | -13.64 | -3.496E-02 | -9.82E-02 | 2.114E-01 | -2.815E-01 | 2.338E-01 | -1.183E-01 | 3.747E-02 | -7.19E-03 | 6.5E-04 |
| 10 | 4.422 | 3.985E-02 | -2.371E-01 | 2.997E-01 | -2.726E-01 | 1.799E-01 | -8.353E-02 | 2.647E-02 | -5.04E-03 | 4.2E-04 |
| 11 | 0.6571 | 1.275E-01 | -3.031E-01 | 2.705E-01 | -1.538E-01 | 6.748E-02 | -2.173E-02 | 4.56E-03 | -5.4E-04 | 3E-05 |
| 12 | 2.756 | 2.527E-02 | -9.362E-02 | 5.901E-02 | -1.293E-02 | -1.22E-03 | 1.04E-03 | -1.5E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.234 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.14, 1.639 for 1.64 /
  23.54, 1.661 for 1.66 / 20.35 the focal length is 7.511 mm and the rays meet; with the printed
  ones it is 7.676 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
- Rays in the inner 75 percent of the aperture meet within 3.5 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
