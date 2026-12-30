# Miniature camera lens, 6 elements, 3.9 mm, f/1.86

- lens: US11474328B2/example-2
- source: US11474328B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 1.86
- half_field_deg: 40.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.9 mm at f/1.86, with a
half field of 40.47 degrees.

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
- Half field: 40.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.42 | air | stop |
| 2 | 1.467 | 0.695 | 1.54 / 56 | element 1, asphere |
| 3 | 9.431 | 0.037 | air | asphere |
| 4 | 9.009 | 0.22 | 1.66 / 20.37 | element 2, asphere |
| 5 | 3.199 | 0.343 | air | asphere |
| 6 | -37.355 | 0.221 | 1.66 / 20.37 | element 3, asphere |
| 7 | 25.950 | 0.138 | air | asphere |
| 8 | 6.983 | 0.371 | 1.54 / 56 | element 4, asphere |
| 9 | 3.697 | 0.243 | air | asphere |
| 10 | 7.729 | 0.528 | 1.54 / 56 | element 5, asphere |
| 11 | -1.482 | 0.556 | air | asphere |
| 12 | -1.460 | 0.298 | 1.54 / 56 | element 6, asphere |
| 13 | 7.580 | 0.308 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.77801 | 2.7461E-02 | 4.0041E-02 | -9.2218E-02 | 1.8543E-01 | -2.2203E-01 | 1.5065E-01 | -4.7837E-02 |
| 3 | 55.237 | -1.5041E-01 | 3.2778E-01 | -4.1514E-01 | 3.0034E-01 | -2.2813E-01 | 1.9436E-01 | -8.0143E-02 |
| 4 | 76.781 | -1.8769E-01 | 6.0178E-01 | -1.3779E+00 | 2.4802E+00 | -3.152E+00 | 2.3405E+00 | -7.2989E-01 |
| 5 | -25.405 | 4.9951E-02 | 2.0639E-01 | -7.4344E-01 | 1.6095E+00 | -2.1271E+00 | 1.5138E+00 | -4.0677E-01 |
| 6 | 60.784 | -1.9346E-01 | 5.7273E-01 | -2.8298E+00 | 6.991E+00 | -1.036E+01 | 8.1242E+00 | -2.5095E+00 |
| 7 | 89.387 | -3.0134E-01 | 8.8154E-01 | -2.5067E+00 | 4.3373E+00 | -4.6102E+00 | 2.7521E+00 | -6.5865E-01 |
| 8 | -31.525 | -4.9625E-01 | 1.0511E+00 | -1.7493E+00 | 1.9817E+00 | -1.3227E+00 | 4.6788E-01 | -6.7675E-02 |
| 9 | -96.809 | -2.4195E-01 | 1.3613E-01 | 6.7663E-03 | -2.3093E-01 | 3.0802E-01 | -1.5843E-01 | 2.8744E-02 |
| 10 | -24.236 | -1.399E-01 | 1.0477E-01 | -5.1634E-02 | -7.1285E-02 | 8.6309E-02 | -3.6846E-02 | 6.0111E-03 |
| 11 | -8.1771 | -1.7455E-01 | 2.5268E-01 | -1.7107E-01 | 4.8264E-02 | -1.3772E-03 | -1.6594E-03 | 2.0354E-04 |
| 12 | -0.68126 | 9.9805E-02 | -6.5556E-02 | 3.65E-02 | -9.6552E-03 | 1.3216E-03 | -8.8157E-05 | 2.2302E-06 |
| 13 | -92.373 | -2.2676E-02 | -7.728E-03 | 4.7919E-03 | -1.3134E-03 | 1.6836E-04 | -6.1768E-06 | -2.2399E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.0754 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56 the
  focal length is 3.903 mm and the rays meet; with the printed ones it is 3.967 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
