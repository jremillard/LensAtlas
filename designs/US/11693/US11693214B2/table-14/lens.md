# Miniature camera lens, 5 elements, 7.19 mm, f/2.28

- lens: US11693214B2/table-14
- source: US11693214B2
- example: Table 14, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.19
- f_number: 2.28
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 7.19 mm at f/2.28, with a half field
of 16.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.28 (focal length divided by entrance pupil diameter).
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8680 | 1.2693 | 1.55 / 56.1 | element 1, asphere |
| 2 | -4.5290 | 0.0541 | air | asphere |
| 3 | -4.0217 | 0.3139 | 1.65 / 23.5 | element 2, asphere |
| 4 | 4.3609 | 0.33 | air | asphere |
| 5 | infinity | 0.2938 | air | stop |
| 6 | 11.7405 | 0.3283 | 1.68 / 31.0 | element 3, asphere |
| 7 | -11.1382 | 0.3118 | air | asphere |
| 8 | -4.8033 | 0.26 | 1.55 / 56.1 | element 4, asphere |
| 9 | 10.1139 | 1.6646 | air | asphere |
| 10 | -4.8993 | 0.2745 | 1.55 / 56.1 | element 5, asphere |
| 11 | -14.6970 | 0.4835 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.606 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3307 | 3.7194E-03 | 9.0984E-03 | -1.5246E-02 | 2.2521E-02 | -2.1619E-02 | 1.3679E-02 | -5.4712E-03 | 1.265E-03 | -1.3064E-04 |
| 2 | -52.1627 | -2.3425E-02 | 2.5578E-01 | -6.34E-01 | 8.206E-01 | -6.4205E-01 | 3.1721E-01 | -9.7532E-02 | 1.7132E-02 | -1.3185E-03 |
| 3 | -48.5888 | -2.4665E-02 | 2.9247E-01 | -7.8391E-01 | 1.0842E+00 | -8.94E-01 | 4.6014E-01 | -1.4555E-01 | 2.5959E-02 | -1.9947E-03 |
| 4 | -48.3575 | 1.2252E-01 | -1.3913E-01 | 4.3799E-01 | -1.4254E+00 | 2.8749E+00 | -3.4342E+00 | 2.4228E+00 | -9.3833E-01 | 1.5476E-01 |
| 6 | 99 | -5.3579E-02 | 7.5157E-04 | -1.8154E-01 | 2.5464E-01 | -2.1792E-01 | 9.7129E-02 | -1.5753E-02 | 0 | 0 |
| 7 | 33.8206 | -5.8545E-02 | -2.0826E-02 | -5.3441E-02 | 7.6002E-02 | -3.8984E-02 | 1.0369E-03 | 4.5318E-03 | 0 | 0 |
| 8 | -54.7704 | -6.4303E-02 | 1.1747E-01 | -4.1306E-02 | -5.8346E-03 | 6.0975E-03 | -1.1967E-03 | 7.5596E-05 | 0 | 0 |
| 9 | 52.2955 | 4.8062E-02 | 5.3285E-02 | 1.8623E-02 | -5.179E-02 | 2.8952E-02 | -7.6647E-03 | 7.7675E-04 | 0 | 0 |
| 10 | -9.7327 | -2.0485E-01 | 9.7262E-02 | -5.8755E-02 | 2.4421E-02 | -4.8151E-03 | 4.0768E-04 | -1.0561E-05 | 0 | 0 |
| 11 | 80.6212 | -1.9494E-01 | 9.9115E-02 | -5.7283E-02 | 2.1529E-02 | -4.1722E-03 | 1.7479E-04 | 3.0156E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.19 | mm | 0.0288 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2 the focal length is
  7.201 mm and the rays meet; with the printed ones it is 7.201 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12.
- The patent prints A4 of surface 11 (S10) as +1.9494E-01. This is a misprint, -1.9494E-01 is used
  here: with the printed sign rays off the axis miss each other by 80 to 130 micrometers at a third
  of the field, with the other one by less than 5.
