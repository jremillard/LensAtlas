# Miniature camera lens, 6 elements, 3.89 mm, f/2

- lens: US10302909B2/example-1
- source: US10302909B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.89 mm at f/2, with a half
field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air |  |
| 2 | infinity | -0.3 | air | stop |
| 3 | 1.421 | 0.629 | 1.544 / 56.000 | element 1, asphere |
| 4 | 8.800 | 0.105 | air | asphere |
| 5 | 13.326 | 0.239 | 1.651 / 21.500 | element 2, asphere |
| 6 | 3.196 | 0.324 | air | asphere |
| 7 | 56.461 | 0.375 | 1.544 / 56.000 | element 3, asphere |
| 8 | -4.757 | 0.342 | air | asphere |
| 9 | -0.933 | 0.302 | 1.651 / 21.500 | element 4, asphere |
| 10 | -1.287 | 0.054 | air | asphere |
| 11 | 1.594 | 0.496 | 1.544 / 56.000 | element 5, asphere |
| 12 | 3.509 | 0.402 | air | asphere |
| 13 | -2.437 | 0.352 | 1.535 / 56.000 | element 6, asphere |
| 14 | -531.535 | 0.307 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.167 | filter or cover glass |
| 16 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.21156 | 1.84E-02 | -1.0375E-01 | 4.584E-01 | -1.106E+00 | 1.432E+00 | -9.595E-01 | 2.3674E-01 |
| 4 | 19.788 | -1.3383E-01 | 3.3723E-01 | -1.4023E+00 | 4.3185E+00 | -7.9438E+00 | 7.5364E+00 | -2.8762E+00 |
| 5 | 199.6 | -1.8482E-01 | 3.501E-01 | -2.9659E-01 | 3.6527E-01 | -1.1238E+00 | 1.7295E+00 | -9.0914E-01 |
| 6 | -23.973 | -1.0924E-02 | 3.4261E-01 | -9.5442E-01 | 3.0474E+00 | -5.9281E+00 | 6.0047E+00 | -2.2048E+00 |
| 7 | -200.05 | -1.6042E-01 | -8.2262E-02 | 1.1973E-01 | -4.6005E-01 | 1.1688E+00 | -1.8692E+00 | 1.3536E+00 |
| 8 | 9.1747 | -8.4133E-02 | 5.0657E-02 | -4.8933E-01 | 1.2412E+00 | -1.5349E+00 | 9.4097E-01 | -1.9431E-01 |
| 9 | -3.8672 | 5.3042E-02 | -3.1856E-01 | 5.5836E-01 | -2.9469E-01 | -6.1208E-02 | 1.1252E-01 | -3.2462E-02 |
| 10 | -0.82613 | 6.7135E-02 | -7.0244E-02 | 1.2369E-01 | -3.6117E-02 | -1.05E-02 | 3.8368E-03 | 4.5103E-06 |
| 11 | -10.42 | -8.5886E-02 | -6.4647E-02 | 9.1343E-02 | -6.8859E-02 | 2.1715E-02 | -1.3719E-03 | -2.5702E-04 |
| 12 | -9.6324 | 7.3665E-03 | -1.931E-01 | 1.9947E-01 | -1.3122E-01 | 5.1044E-02 | -1.0271E-02 | 8.2595E-04 |
| 13 | -0.039509 | 1.027E-01 | -2.258E-01 | 1.6222E-01 | -5.4691E-02 | 9.9585E-03 | -9.5224E-04 | 3.7866E-05 |
| 14 | -1293.6 | 2.7623E-02 | -1.1711E-01 | 8.444E-02 | -2.9048E-02 | 5.2326E-03 | -4.7377E-04 | 1.7037E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 0.51 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
