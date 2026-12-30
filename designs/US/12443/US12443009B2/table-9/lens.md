# Miniature camera lens, 8 elements, 7.24 mm

- lens: US12443009B2/table-9
- source: US12443009B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.24
- half_field_deg: 43.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 16 aspheric surfaces. The focal length is 7.24 mm, with a half field
of 43.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.626 | 0.873 | 1.544 / 56.0 | element 1, asphere |
| 2 | 8.871 | 0.027 | air | asphere |
| 3 | 4.527 | 0.22 | 1.680 / 18.2 | element 2, asphere |
| 4 | 3.176 | 0.259 | air | asphere |
| 5 | 7.225 | 0.454 | 1.535 / 55.7 | element 3, asphere |
| 6 | 15.902 | 0.46 | air | asphere |
| 7 | 87.672 | 0.275 | 1.680 / 18.2 | element 4, asphere |
| 8 | 90.471 | 0.095 | air | asphere |
| 9 | -9.099 | 0.305 | 1.567 / 37.4 | element 5, asphere |
| 10 | -10.899 | 0.595 | air | asphere |
| 11 | 11.730 | 0.342 | 1.614 / 25.9 | element 6, asphere |
| 12 | 7.006 | 0.346 | air | asphere |
| 13 | 6.009 | 0.455 | 1.567 / 37.4 | element 7, asphere |
| 14 | -39.843 | 1.363 | air | asphere |
| 15 | -34.685 | 0.515 | 1.535 / 55.7 | element 8, asphere |
| 16 | 3.258 | 0.3 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 18 | infinity | 0.826 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.895 | 2.17E-02 | -1.014E-01 | 3.488E-01 | -7.332E-01 | 1.026E+00 | -1.001E+00 | 7E-01 | -3.553E-01 | 1.311E-01 | -3.481E-02 | 6.472E-03 | -7.991E-04 | 5.884E-05 | -1.954E-06 |
| 2 | 21.148 | 1.487E-02 | -2.277E-01 | 9.573E-01 | -2.283E+00 | 3.598E+00 | -3.983E+00 | 3.191E+00 | -1.873E+00 | 8.058E-01 | -2.51E-01 | 5.509E-02 | -8.073E-03 | 7.089E-04 | -2.82E-05 |
| 3 | -19.749 | -1.366E-02 | 1.435E-02 | 2.98E-02 | -3.391E-02 | -8.203E-02 | 2.438E-01 | -3.011E-01 | 2.264E-01 | -1.136E-01 | 3.898E-02 | -9.07E-03 | 1.37E-03 | -1.212E-04 | 4.766E-06 |
| 4 | -5.002 | 7.491E-04 | -6.562E-02 | 3.269E-01 | -8.594E-01 | 1.501E+00 | -1.852E+00 | 1.656E+00 | -1.086E+00 | 5.218E-01 | -1.813E-01 | 4.432E-02 | -7.219E-03 | 7.029E-04 | -3.092E-05 |
| 5 | 4.823 | -1.298E-02 | 8.776E-02 | -3.606E-01 | 1.013E+00 | -1.94E+00 | 2.635E+00 | -2.597E+00 | 1.877E+00 | -9.947E-01 | 3.821E-01 | -1.035E-01 | 1.873E-02 | -2.033E-03 | 1E-04 |
| 6 | -52.841 | -5.756E-03 | 6.276E-02 | -3.187E-01 | 1.131E+00 | -2.828E+00 | 5.083E+00 | -6.595E+00 | 6.185E+00 | -4.176E+00 | 2.005E+00 | -6.665E-01 | 1.457E-01 | -1.88E-02 | 1.086E-03 |
| 7 | -99 | 3.866E-02 | -5.587E-01 | 2.912E+00 | -1E+01 | 2.345E+01 | -3.874E+01 | 4.599E+01 | -3.964E+01 | 2.481E+01 | -1.116E+01 | 3.508E+00 | -7.318E-01 | 9.097E-02 | -5.098E-03 |
| 8 | -90.482 | 1.738E-02 | -1.235E-01 | 3.137E-01 | -6.306E-01 | 9.128E-01 | -9.402E-01 | 6.842E-01 | -3.46E-01 | 1.172E-01 | -2.427E-02 | 2.176E-03 | 1.992E-04 | -6.671E-05 | 4.707E-06 |
| 9 | 3.924 | 2.487E-02 | -4.49E-02 | 5.471E-02 | -9.463E-02 | 1.763E-01 | -2.442E-01 | 2.303E-01 | -1.477E-01 | 6.493E-02 | -1.957E-02 | 3.973E-03 | -5.197E-04 | 3.955E-05 | -1.331E-06 |
| 10 | 9.132 | -1.359E-02 | 4.159E-02 | -1.281E-01 | 2.132E-01 | -2.243E-01 | 1.596E-01 | -7.913E-02 | 2.768E-02 | -6.842E-03 | 1.184E-03 | -1.4E-04 | 1.073E-05 | -4.798E-07 | 9.48E-09 |
| 11 | -6.15 | -1.933E-02 | -6.914E-02 | 1.916E-01 | -3.163E-01 | 3.512E-01 | -2.742E-01 | 1.536E-01 | -6.223E-02 | 1.823E-02 | -3.817E-03 | 5.558E-04 | -5.337E-05 | 3.036E-06 | -7.736E-08 |
| 12 | 2.18 | -5.545E-02 | -3.5E-03 | 4.333E-02 | -7.184E-02 | 7.034E-02 | -4.607E-02 | 2.101E-02 | -6.793E-03 | 1.564E-03 | -2.543E-04 | 2.844E-05 | -2.081E-06 | 8.959E-08 | -1.72E-09 |
| 13 | 2.311 | -3.181E-02 | 7.627E-03 | -3.057E-03 | -5.23E-03 | 6.504E-03 | -3.628E-03 | 1.272E-03 | -3.062E-04 | 5.197E-05 | -6.201E-06 | 5.08E-07 | -2.715E-08 | 8.52E-10 | -1.19E-11 |
| 14 | -99 | -1.619E-03 | 7.334E-03 | -8.38E-03 | 2.577E-03 | 4.377E-05 | -2.407E-04 | 7.824E-05 | -1.406E-05 | 1.664E-06 | -1.364E-07 | 7.778E-09 | -2.969E-10 | 6.859E-12 | -7.264E-14 |
| 15 | 7.851 | -9.858E-02 | 5.306E-02 | -2.157E-02 | 6.054E-03 | -1.155E-03 | 1.538E-04 | -1.467E-05 | 1.017E-06 | -5.139E-08 | 1.875E-09 | -4.812E-11 | 8.251E-13 | -8.486E-15 | 3.961E-17 |
| 16 | -12.311 | -6.582E-02 | 3.441E-02 | -1.272E-02 | 3.231E-03 | -5.794E-04 | 7.508E-05 | -7.124E-06 | 4.972E-07 | -2.541E-08 | 9.376E-10 | -2.427E-11 | 4.175E-13 | -4.284E-15 | 1.984E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.24 | mm | 0.029 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
