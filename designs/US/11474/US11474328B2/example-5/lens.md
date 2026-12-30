# Miniature camera lens, 6 elements, 4.77 mm, f/1.84

- lens: US11474328B2/example-5
- source: US11474328B2
- example: Example 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.77
- f_number: 1.84
- half_field_deg: 41.125
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.77 mm at f/1.84, with a
half field of 41.125 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.84 (focal length divided by entrance pupil diameter).
- Half field: 41.125 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.553 | air | stop |
| 2 | 1.753 | 0.885 | 1.54 / 56 | element 1, asphere |
| 3 | 8.804 | 0.049 | air | asphere |
| 4 | 11.924 | 0.237 | 1.67 / 19.24 | element 2, asphere |
| 5 | 3.925 | 0.365 | air | asphere |
| 6 | -305.149 | 0.242 | 1.67 / 19.24 | element 3, asphere |
| 7 | -146.475 | 0.368 | air | asphere |
| 8 | 6.272 | 0.363 | 1.54 / 56 | element 4, asphere |
| 9 | 3.451 | 0.292 | air | asphere |
| 10 | 7.840 | 0.571 | 1.54 / 56 | element 5, asphere |
| 11 | -2.206 | 0.767 | air | asphere |
| 12 | -1.886 | 0.4 | 1.54 / 56 | element 6, asphere |
| 13 | 7.542 | 0.308 | air | asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.424 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.75154 | 1.8797E-02 | -2.4137E-03 | 2.3435E-02 | -3.5237E-02 | 2.6429E-02 | -9.0451E-03 | 8.1844E-04 |
| 3 | 47.474 | -1.4069E-01 | 3.0019E-01 | -4.941E-01 | 5.702E-01 | -4.3367E-01 | 1.8633E-01 | -3.4442E-02 |
| 4 | 97.527 | -1.5696E-01 | 4.2609E-01 | -7.524E-01 | 9.5218E-01 | -7.8429E-01 | 3.6675E-01 | -7.2805E-02 |
| 5 | -20.651 | -1.7659E-02 | 2.8536E-01 | -7.1209E-01 | 1.1764E+00 | -1.1881E+00 | 6.5829E-01 | -1.5144E-01 |
| 6 | 58.15 | -1.2828E-01 | 1.3778E-01 | -4.2443E-01 | 7.2366E-01 | -8.0448E-01 | 4.8829E-01 | -1.1727E-01 |
| 7 | 86.08 | -1.4116E-01 | 1.9184E-01 | -4.1122E-01 | 5.4034E-01 | -4.3689E-01 | 1.9512E-01 | -3.204E-02 |
| 8 | -30.881 | -1.9294E-01 | 1.6049E-01 | -9.5454E-02 | 1.9503E-02 | 9.3156E-03 | -4.7902E-03 | 5.6506E-04 |
| 9 | -8.8588 | -1.8496E-01 | 9.197E-02 | -3.2869E-02 | -3.8301E-03 | 8.0034E-03 | -2.2142E-03 | 1.8229E-04 |
| 10 | -0.31743 | -1.4349E-02 | -1.8839E-02 | 1.2083E-02 | -6.8625E-03 | 5.0504E-04 | 3.5576E-04 | -5.1772E-05 |
| 11 | -4.6974 | 3.0476E-02 | -9.7082E-03 | 1.6091E-02 | -1.4807E-02 | 5.2286E-03 | -8.1746E-04 | 4.7966E-05 |
| 12 | -0.66167 | 4.3174E-02 | -2.0758E-02 | 9.2553E-03 | -1.9821E-03 | 2.3059E-04 | -1.418E-05 | 3.6756E-07 |
| 13 | -92.216 | -1.8642E-02 | 1.9625E-03 | -1.7856E-04 | -2.7665E-05 | 7.4236E-06 | -4.8628E-07 | 9.0375E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.77 | mm | 0.102 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56 the
  focal length is 4.783 mm and the rays meet; with the printed ones it is 4.863 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
