# Miniature camera lens, 6 elements, 3.88 mm, f/2

- lens: US10302909B2/example-2
- source: US10302909B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.88 mm at f/2, with a half
field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.327 | air |  |
| 2 | infinity | -0.327 | air | stop |
| 3 | 1.423 | 0.629 | 1.544 / 56.000 | element 1, asphere |
| 4 | 8.844 | 0.105 | air | asphere |
| 5 | 13.342 | 0.24 | 1.651 / 21.500 | element 2, asphere |
| 6 | 3.191 | 0.321 | air | asphere |
| 7 | 76.456 | 0.375 | 1.544 / 56.000 | element 3, asphere |
| 8 | -4.704 | 0.34 | air | asphere |
| 9 | -0.935 | 0.3 | 1.651 / 21.500 | element 4, asphere |
| 10 | -1.290 | 0.054 | air | asphere |
| 11 | 1.598 | 0.505 | 1.544 / 56.000 | element 5, asphere |
| 12 | 3.532 | 0.397 | air | asphere |
| 13 | -2.441 | 0.351 | 1.535 / 56.000 | element 6, asphere |
| 14 | -44.788 | 0.35 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.167 | filter or cover glass |
| 16 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.21068 | 1.8456E-02 | -1.0364E-01 | 4.5838E-01 | -1.1063E+00 | 1.4314E+00 | -9.6001E-01 | 2.3708E-01 |
| 4 | 20.422 | -1.3366E-01 | 3.3693E-01 | -1.4034E+00 | 4.3167E+00 | -7.9455E+00 | 7.5364E+00 | -2.872E+00 |
| 5 | 200 | -1.8491E-01 | 3.5028E-01 | -2.9639E-01 | 3.646E-01 | -1.1263E+00 | 1.7259E+00 | -9.0811E-01 |
| 6 | -23.869 | -1.102E-02 | 3.4179E-01 | -9.5536E-01 | 3.0478E+00 | -5.9263E+00 | 6.0032E+00 | -2.2223E+00 |
| 7 | -200 | -1.6041E-01 | -8.1879E-02 | 1.1847E-01 | -4.6313E-01 | 1.1656E+00 | -1.8689E+00 | 1.3601E+00 |
| 8 | 9.2746 | -8.4559E-02 | 5.0537E-02 | -4.8834E-01 | 1.2425E+00 | -1.534E+00 | 9.4117E-01 | -1.9481E-01 |
| 9 | -3.8492 | 5.362E-02 | -3.181E-01 | 5.5834E-01 | -2.9473E-01 | -6.1125E-02 | 1.1268E-01 | -3.2276E-02 |
| 10 | -0.8186 | 6.6518E-02 | -7.0297E-02 | 1.2388E-01 | -3.602E-02 | -1.0475E-02 | 3.837E-03 | 4.5103E-06 |
| 11 | -10.326 | -8.575E-02 | -6.4731E-02 | 9.1308E-02 | -6.8868E-02 | 2.1713E-02 | -1.3723E-03 | -2.5691E-04 |
| 12 | -9.6924 | 6.5469E-03 | -1.9336E-01 | 1.9941E-01 | -1.3123E-01 | 5.1045E-02 | -1.027E-02 | 8.2612E-04 |
| 13 | -0.038076 | 1.0197E-01 | -2.2577E-01 | 1.6223E-01 | -5.469E-02 | 9.9586E-03 | -9.5227E-04 | 3.7854E-05 |
| 14 | -82970 | 2.9142E-02 | -1.173E-01 | 8.4428E-02 | -2.9048E-02 | 5.2327E-03 | -4.7375E-04 | 1.7039E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
