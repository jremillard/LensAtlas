# Miniature camera lens, 5 elements, 7.48 mm, f/2.4

- lens: US11500177B2/example-3
- source: US11500177B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- f_number: 2.4
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 7.48 mm at f/2.4, with a half field of 15.1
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
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.72 | air | stop |
| 2 | 1.7842 | 1.1109 | 1.544 / 55.93 | element 1, asphere |
| 3 | -12.2559 | 0.1745 | air | asphere |
| 4 | 12.8677 | 0.5415 | 1.671 / 19.24 | element 2, asphere |
| 5 | 2.4545 | 0.4471 | air | asphere |
| 6 | -6.5598 | 0.3018 | 1.544 / 55.93 | element 3, asphere |
| 7 | 8.3901 | 1.9894 | air | asphere |
| 8 | -4.6363 | 0.5577 | 1.671 / 19.24 | element 4, asphere |
| 9 | -2.1388 | 0.0502 | air | asphere |
| 10 | -1.9143 | 0.39 | 1.544 / 55.93 | element 5, asphere |
| 11 | -4.7363 | 0.1 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.6263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.4255918 | -5.161357E-02 | 2.247567E-01 | -5.050674E-01 | 7.088223E-01 | -6.361469E-01 | 3.657566E-01 | -1.303554E-01 | 2.623078E-02 | -2.280302E-03 |
| 3 | -4.189796 | -9.581518E-02 | 5.544263E-01 | -1.349428E+00 | 1.981171E+00 | -1.860411E+00 | 1.122967E+00 | -4.216575E-01 | 8.966483E-02 | -8.256129E-03 |
| 4 | 73.70952 | -1.215112E-01 | 7.736961E-01 | -2.282561E+00 | 4.098076E+00 | -4.705855E+00 | 3.46821E+00 | -1.586002E+00 | 4.09444E-01 | -4.561613E-02 |
| 5 | -23.77102 | -1.434538E-01 | 3.64106E+00 | -2.233903E+01 | 8.117894E+01 | -1.854261E+02 | 2.69139E+02 | -2.405989E+02 | 1.207425E+02 | -2.600819E+01 |
| 6 | -69.44437 | 1.547358E-01 | 6.471689E-02 | -1.15615E+00 | 5.375622E+00 | -1.332243E+01 | 1.953774E+01 | -1.696572E+01 | 8.086216E+00 | -1.633928E+00 |
| 7 | 38.84352 | 2.7495E-01 | -7.552064E-01 | 3.564938E+00 | -1.067174E+01 | 2.005549E+01 | -2.374388E+01 | 1.711546E+01 | -6.80244E+00 | 1.134549E+00 |
| 8 | -27.24188 | -2.980432E-02 | 5.972023E-02 | -2.11338E-01 | 3.459293E-01 | -3.092579E-01 | 1.579299E-01 | -4.613481E-02 | 7.216404E-03 | -4.708373E-04 |
| 9 | -1.877642 | 1.050089E-01 | -1.337822E-01 | -6.761692E-02 | 2.53949E-01 | -2.254581E-01 | 1.008695E-01 | -2.507138E-02 | 3.335966E-03 | -1.874358E-04 |
| 10 | -2.372566 | 1.279851E-01 | -2.885315E-01 | 2.643489E-01 | -1.168955E-01 | 2.236758E-02 | 1.098722E-03 | -1.346818E-03 | 2.403235E-04 | -1.495536E-05 |
| 11 | 3.85393 | -9.776447E-03 | -6.944403E-02 | 1.639667E-01 | -1.709064E-01 | 1.011728E-01 | -3.571004E-02 | 7.434219E-03 | -8.441254E-04 | 4.044499E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.0299 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.7 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
