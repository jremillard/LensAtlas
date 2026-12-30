# Miniature camera lens, 5 elements, 8.11 mm, f/2.4

- lens: US11927827B2/example-4
- source: US11927827B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.11
- f_number: 2.4
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 8.11 mm at f/2.4, with a half field of 17.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8467 | air | stop |
| 2 | 1.9032 | 1.2201 | 1.535 / 55.69 | element 1, asphere |
| 3 | 128.5200 | 0.0814 | air | asphere |
| 4 | 2.6678 | 0.3 | 1.671 / 19.24 | element 2, asphere |
| 5 | 1.8405 | 0.5149 | air | asphere |
| 6 | -3.3745 | 0.4948 | 1.614 / 25.59 | element 3, asphere |
| 7 | -22.5209 | 2.0585 | air | asphere |
| 8 | -13.9818 | 0.34 | 1.535 / 55.69 | element 4, asphere |
| 9 | 5.1344 | 0.2838 | air | asphere |
| 10 | infinity | 0.885 | 1.671 / 19.24 | element 5, asphere |
| 11 | -4.6059 | 0.4272 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.3838 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.1948727 | 1.669056E-03 | 4.917442E-03 | -1.420004E-02 | 2.316117E-02 | -2.246843E-02 | 1.323657E-02 | -4.663353E-03 | 9.054558E-04 | -7.543825E-05 |
| 3 | 0.01274648 | -6.392608E-02 | 1.521925E-01 | -1.847388E-01 | 1.313067E-01 | -4.740108E-02 | 3.945578E-04 | 6.408997E-03 | -2.197177E-03 | 2.442517E-04 |
| 4 | -0.3162982 | -1.149729E-01 | 1.00591E-01 | 1.689105E-01 | -6.453472E-01 | 9.787108E-01 | -8.439413E-01 | 4.261025E-01 | -1.17655E-01 | 1.380501E-02 |
| 5 | -1.327622 | -5.765535E-02 | 3.044281E-02 | 4.347724E-01 | -1.416366E+00 | 2.75764E+00 | -3.378854E+00 | 2.620044E+00 | -1.18938E+00 | 2.425262E-01 |
| 6 | -7.627307 | 9.362114E-02 | -2.981006E-01 | 1.712801E+00 | -5.522374E+00 | 1.106112E+01 | -1.392846E+01 | 1.072072E+01 | -4.611406E+00 | 8.498238E-01 |
| 7 | 9.878465 | 1.373227E-01 | -1.534121E-01 | 7.605775E-01 | -2.029448E+00 | 3.270412E+00 | -3.248621E+00 | 1.916202E+00 | -6.048751E-01 | 7.894907E-02 |
| 8 | -9.998771 | -6.114351E-02 | 3.581298E-02 | -3.236442E-02 | 3.311733E-02 | -2.232281E-02 | 8.940946E-03 | -2.075222E-03 | 2.580235E-04 | -1.326716E-05 |
| 9 | -0.2278221 | -7.583022E-02 | 3.445127E-02 | -3.71703E-02 | 3.454092E-02 | -1.889444E-02 | 5.968675E-03 | -1.079474E-03 | 1.035829E-04 | -4.071026E-06 |
| 10 | 7.907961 | -2.23674E-02 | 2.512887E-02 | -4.377586E-02 | 3.795814E-02 | -1.828933E-02 | 5.16924E-03 | -8.520552E-04 | 7.586242E-05 | -2.82039E-06 |
| 11 | 0.7718785 | -1.643883E-02 | 1.271762E-02 | -1.057126E-02 | 5.190024E-03 | -1.368957E-03 | 1.561833E-04 | 4.405767E-06 | -2.580998E-06 | 1.627237E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.11 | mm | 0.0324 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.5 deg | 2.56 | mm | 0.0256 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
