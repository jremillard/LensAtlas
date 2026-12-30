# Miniature camera lens, 5 elements, 7.51 mm, f/2.4

- lens: US11500177B2/example-4
- source: US11500177B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.51
- f_number: 2.4
- half_field_deg: 15.0
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 7.51 mm at f/2.4, with a half field of 15.0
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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8101 | air | stop |
| 2 | 1.7476 | 1.15 | 1.544 / 55.93 | element 1, asphere |
| 3 | -12.7748 | 0.2221 | air | asphere |
| 4 | 7.1619 | 0.3705 | 1.671 / 19.24 | element 2, asphere |
| 5 | 1.9924 | 0.4552 | air | asphere |
| 6 | -106.7772 | 0.3465 | 1.544 / 55.93 | element 3, asphere |
| 7 | 3.9341 | 1.9441 | air | asphere |
| 8 | -4.6956 | 0.6416 | 1.671 / 19.24 | element 4, asphere |
| 9 | -2.7824 | 0.0501 | air | asphere |
| 10 | -2.6891 | 0.39 | 1.544 / 55.93 | element 5, asphere |
| 11 | -4.5839 | 0.1294 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.5895 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.7556243 | -3.253018E-02 | 2.027692E-01 | -4.514679E-01 | 6.088359E-01 | -5.174769E-01 | 2.804357E-01 | -9.398112E-02 | 1.774726E-02 | -1.441669E-03 |
| 3 | -43.20273 | -3.207601E-03 | 2.020017E-01 | -7.354814E-01 | 1.379609E+00 | -1.524426E+00 | 1.035218E+00 | -4.259982E-01 | 9.767885E-02 | -9.590552E-03 |
| 4 | 26.70444 | -8.333016E-02 | 6.125861E-01 | -2.695444E+00 | 6.772049E+00 | -1.015622E+01 | 9.374839E+00 | -5.245898E+00 | 1.63567E+00 | -2.184406E-01 |
| 5 | -6.176005 | -2.642009E-01 | 4.223481E+00 | -2.684801E+01 | 1.031412E+02 | -2.475674E+02 | 3.768386E+02 | -3.537039E+02 | 1.868067E+02 | -4.246874E+01 |
| 6 | -89.37349 | 1.544996E-01 | -6.56589E-02 | -7.868921E-01 | 5.998122E+00 | -1.821531E+01 | 3.026191E+01 | -2.890805E+01 | 1.493796E+01 | -3.246177E+00 |
| 7 | 12.66477 | 2.353277E-01 | -9.269028E-01 | 4.740977E+00 | -1.46531E+01 | 2.798015E+01 | -3.345896E+01 | 2.420978E+01 | -9.548502E+00 | 1.550208E+00 |
| 8 | -36.73856 | -4.109771E-02 | 5.295352E-02 | -1.153473E-01 | 1.621278E-01 | -1.279876E-01 | 5.878045E-02 | -1.565687E-02 | 2.252312E-03 | -1.358966E-04 |
| 9 | -0.03996299 | -2.713096E-01 | 7.320515E-01 | -1.01234E+00 | 8.062977E-01 | -3.858731E-01 | 1.120035E-01 | -1.909788E-02 | 1.736989E-03 | -6.392981E-05 |
| 10 | -2.474461 | -4.490529E-01 | 1.12028E+00 | -1.432512E+00 | 1.069894E+00 | -4.895669E-01 | 1.39041E-01 | -2.386868E-02 | 2.265323E-03 | -9.120142E-05 |
| 11 | 1.800493 | -1.041283E-01 | 1.797162E-01 | -1.462349E-01 | 6.664439E-02 | -1.832797E-02 | 3.30167E-03 | -4.454551E-04 | 4.683269E-05 | -2.640791E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.51 | mm | 0.03 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.9 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
