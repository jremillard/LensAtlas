# Wide-angle lens, 6 elements, 2.99 mm, f/2.2

- lens: US10802253B2/example-3
- source: US10802253B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- f_number: 2.2
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 2.99 mm at f/2.2, with a half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.3720 | 0.3917 | 1.639 / 23.25 | element 1, asphere |
| 2 | -5.1973 | 0.0339 | air | asphere |
| 3 | 1.1605 | 0.3073 | 1.661 / 20.37 | element 2, asphere |
| 4 | 1.0358 | 0.4194 | air | asphere |
| 5 | infinity | 0.1437 | air | stop |
| 6 | 3.2153 | 0.6312 | 1.544 / 55.86 | element 3, asphere |
| 7 | -1.6899 | 0.4741 | air | asphere |
| 8 | -1.1307 | 0.3186 | 1.661 / 20.37 | element 4, asphere |
| 9 | -1.9131 | 0.0746 | air | asphere |
| 10 | -1.2820 | 0.4709 | 1.535 / 55.66 | element 5, asphere |
| 11 | -1.4454 | 0.02 | air | asphere |
| 12 | 1.4610 | 0.8306 | 1.614 / 25.58 | element 6, asphere |
| 13 | 1.4206 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 15 | infinity | 0.6646 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.99195 | 2.454532E-01 | -2.659715E-01 | 2.359187E-01 | -1.415844E-01 | 5.145611E-02 | -1.012179E-02 | 8.071564E-04 |
| 2 | 0 | 3.029836E-01 | -5.025882E-01 | 6.800499E-01 | -6.282706E-01 | 3.519436E-01 | -1.066821E-01 | 1.334774E-02 |
| 3 | 0 | -1.858055E-01 | -1.491647E-01 | -1.011986E-01 | 8.913356E-01 | -1.702356E+00 | 1.50598E+00 | -5.086274E-01 |
| 4 | 0 | -3.282448E-01 | 4.038303E-01 | -9.749097E-01 | 5.237332E-01 | 5.897148E+00 | -1.540615E+01 | 1.347634E+01 |
| 6 | 0 | -3.149952E-02 | -4.169246E-02 | 3.192162E-02 | -4.459141E-01 | 8.81713E-01 | -7.717792E-01 | 4.645366E-01 |
| 7 | -0.860095 | -1.672252E-01 | -9.540866E-02 | 6.463326E-01 | -2.507334E+00 | 5.080458E+00 | -5.362281E+00 | 2.353247E+00 |
| 8 | 0 | -5.1426E-01 | 5.989527E-01 | -1.40465E-01 | 1.655739E+00 | -3.043188E+00 | 2.109249E+00 | -5.133556E-01 |
| 9 | -18.64613 | -1.896724E-01 | -6.304493E-01 | 1.046073E+00 | -4.212104E-01 | 8.726636E-02 | -1.124756E-01 | 5.399278E-02 |
| 10 | 0 | 1.496952E+00 | -3.944496E+00 | 7.078588E+00 | -8.891211E+00 | 7.140681E+00 | -3.239592E+00 | 6.332262E-01 |
| 11 | 0 | 1.237207E-01 | 3.834365E-01 | -4.024719E-01 | -2.487491E-01 | 5.497054E-01 | -2.943441E-01 | 5.423131E-02 |
| 12 | -15.88821 | -2.710034E-02 | -3.156474E-01 | 6.56147E-01 | -6.819475E-01 | 3.776031E-01 | -1.070556E-01 | 1.216009E-02 |
| 13 | -1.788249 | -2.807268E-01 | 1.996027E-01 | -1.006005E-01 | 3.20355E-02 | -6.140247E-03 | 6.427443E-04 | -2.839846E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.0213 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 46 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
