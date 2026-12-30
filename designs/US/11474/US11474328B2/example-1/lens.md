# Miniature camera lens, 6 elements, 3.89 mm, f/1.86

- lens: US11474328B2/example-1
- source: US11474328B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 1.86
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.89 mm at f/1.86, with a
half field of 40.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.86 (focal length divided by entrance pupil diameter).
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.423 | air | stop |
| 2 | 1.452 | 0.7 | 1.54 / 56 | element 1, asphere |
| 3 | 8.755 | 0.034 | air | asphere |
| 4 | 8.602 | 0.22 | 1.66 / 20.37 | element 2, asphere |
| 5 | 3.099 | 0.305 | air | asphere |
| 6 | -58.484 | 0.22 | 1.66 / 20.37 | element 3, asphere |
| 7 | 38.124 | 0.18 | air | asphere |
| 8 | 6.447 | 0.383 | 1.54 / 56 | element 4, asphere |
| 9 | 3.504 | 0.249 | air | asphere |
| 10 | 8.105 | 0.561 | 1.54 / 56 | element 5, asphere |
| 11 | -1.417 | 0.482 | air | asphere |
| 12 | -1.464 | 0.301 | 1.54 / 56 | element 6, asphere |
| 13 | 5.950 | 0.308 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.76748 | 3.1229E-02 | 7.8749E-03 | 4.8847E-02 | -1.2789E-01 | 1.5044E-01 | -7.428E-02 | 5.7099E-03 |
| 3 | 55.237 | -1.5139E-01 | 2.3028E-01 | 8.4627E-02 | -9.7168E-01 | 1.4931E+00 | -9.9187E-01 | 2.4575E-01 |
| 4 | 72.599 | -1.8594E-01 | 5.6162E-01 | -1.2003E+00 | 2.0632E+00 | -2.646E+00 | 2.0613E+00 | -6.8358E-01 |
| 5 | -22.6 | 5.9963E-02 | 1.8856E-01 | -7.1009E-01 | 1.535E+00 | -2.0114E+00 | 1.4146E+00 | -3.677E-01 |
| 6 | 60.784 | -1.7569E-01 | 5.7608E-01 | -3.2005E+00 | 8.763E+00 | -1.4077E+01 | 1.1905E+01 | -4.0138E+00 |
| 7 | 89.387 | -2.0589E-01 | 5.206E-01 | -1.6852E+00 | 3.1348E+00 | -3.4951E+00 | 2.176E+00 | -5.2271E-01 |
| 8 | -31.525 | -3.3717E-01 | 5.509E-01 | -7.8658E-01 | 6.1623E-01 | -1.0266E-01 | -1.1842E-01 | 4.5574E-02 |
| 9 | -99 | -1.2782E-01 | -9.0521E-02 | 3.589E-01 | -6.2035E-01 | 5.472E-01 | -2.2801E-01 | 3.5562E-02 |
| 10 | 20.527 | -1.7067E-01 | 1.812E-01 | -1.8128E-01 | 1.0611E-01 | -6.1093E-02 | 2.5067E-02 | -3.9484E-03 |
| 11 | -4.3353 | -8.0048E-02 | 5.2174E-02 | 8.5279E-02 | -1.195E-01 | 5.5439E-02 | -1.1123E-02 | 8.1699E-04 |
| 12 | -0.67832 | 6.8757E-02 | -1.0224E-02 | 5.5653E-04 | 2.2163E-03 | -8.2593E-04 | 1.1479E-04 | -5.6021E-06 |
| 13 | -92.373 | -2.3973E-02 | -4.0206E-03 | 3.7648E-03 | -1.624E-03 | 3.544E-04 | -3.5993E-05 | 1.3677E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0781 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56 the
  focal length is 3.898 mm and the rays meet; with the printed ones it is 3.96 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
