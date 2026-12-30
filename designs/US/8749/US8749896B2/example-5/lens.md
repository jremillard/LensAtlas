# Miniature camera lens, 6 elements, 4.408 mm, f/2.43

- lens: US8749896B2/example-5
- source: US8749896B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.408
- f_number: 2.43
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
provided with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.408 mm at f/2.43, with a half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.43 (focal length divided by entrance pupil diameter).
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.8526 | 0.728 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 5.3790 | 0.216 | air | asphere |
| 4 | 7.9008 | 0.35 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.7098 | 0.1 | air | asphere |
| 6 | 3.8294 | 0.429 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -49.0566 | 0.52 | air | asphere |
| 8 | -2.6023 | 0.4 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -1.2476 | 0.1 | air | asphere |
| 10 | 4.5059 | 0.4 | 1.63351 / 23.63 | element 5, asphere |
| 11 | 1.8318 | 0.491 | air | asphere |
| 12 | 3.2337 | 0.524 | 1.53391 / 55.89 | element 6, asphere |
| 13 | 1.5390 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.51633 / 64.14 | filter or cover glass |
| 15 | infinity | 0.178 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.2031467 | -1.493162E-02 | 9.743013E-02 | -3.140384E-01 | 5.905527E-01 | -6.024478E-01 | 2.486372E-01 | 6.387669E-02 | -6.936916E-02 |
| 3 | 4.195552 | 1.179916E-02 | -1.115877E-01 | 1.487635E-01 | -2.246619E-01 | 2.261243E-01 | -2.284736E-01 | 1.638492E-01 | -7.378581E-02 |
| 4 | -6.184749 | 1.167215E-02 | -3.239706E-01 | 8.547288E-01 | -2.035745E+00 | 2.760819E+00 | -1.979039E+00 | 5.789816E-01 | -1.896735E-02 |
| 5 | -42.63083 | 5.312612E-02 | -1.937827E-01 | 8.677641E-01 | -2.138116E+00 | 2.700828E+00 | -1.744236E+00 | 4.950198E-01 | -3.234074E-02 |
| 6 | -0.2761375 | -8.731002E-03 | -6.331866E-02 | -4.228501E-02 | 2.070388E-01 | -2.18784E-01 | 1.178926E-01 | -2.715538E-02 | 1.000263E-03 |
| 7 | 48.98416 | -1.028213E-01 | 6.288485E-01 | -2.200557E+00 | 4.294787E+00 | -5.1186E+00 | 3.690096E+00 | -1.51767E+00 | 2.898127E-01 |
| 8 | 0.424318 | 5.833692E-02 | 4.663334E-02 | 1.321162E-01 | -3.765964E-01 | 3.861653E-01 | -1.961896E-01 | 3.510284E-02 | 1.071886E-03 |
| 9 | -9.525822 | 8.896688E-02 | -1.622853E-01 | -5.751647E-02 | 3.65832E-01 | -4.29177E-01 | 2.781225E-01 | -9.782456E-02 | 1.368632E-02 |
| 10 | 1.558786 | 1.003804E-01 | -1.439497E-01 | -2.205203E-02 | 3.62407E-02 | -5.537853E-03 | -4.325643E-03 | 1.280814E-03 | 2.196046E-04 |
| 11 | -25.74112 | 1.777277E-02 | -3.796602E-02 | -2.399995E-02 | 4.183594E-03 | 3.493481E-03 | -4.24256E-04 | -4.296418E-05 | 3.837868E-05 |
| 12 | -3.843733 | -1.107276E-02 | -4.929364E-01 | 3.236916E-01 | -1.17519E-02 | -5.296947E-02 | 2.454097E-02 | -5.557692E-03 | 5.546509E-04 |
| 13 | -7.087386 | -5.771609E-03 | -2.05733E-01 | 1.537157E-01 | -3.770407E-02 | -1.230394E-03 | 3.084195E-03 | -1.027911E-03 | 1.355488E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.408 | mm | 0.0176 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
