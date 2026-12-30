# Miniature camera lens, 6 elements, 5.6 mm, f/2.43

- lens: US11474326B2/example-2
- source: US11474326B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.6
- f_number: 2.43
- half_field_deg: 12.445
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.6 mm at f/2.43, with a
half field of 12.445 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.43 (focal length divided by entrance pupil diameter).
- Half field: 12.445 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4056 | 0.9417 | 1.544 / 56.00 | element 1, asphere |
| 2 | -43.4165 | 0.16 | air | asphere |
| 3 | 11.0320 | 0.23 | 1.661 / 20.40 | element 2, asphere |
| 4 | 2.0239 | 0.1168 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | -31.2658 | 0.2326 | 1.6504 / 21.47 | element 3, asphere |
| 7 | -7.3295 | 0.1 | air | asphere |
| 8 | -21.7194 | 0.23 | 1.544 / 56.00 | element 4, asphere |
| 9 | 8.3983 | 1.0848 | air | asphere |
| 10 | -3.8000 | 0.23 | 1.544 / 56.00 | element 5, asphere |
| 11 | 25.9530 | 0.1397 | air | asphere |
| 12 | -10.9009 | 0.5845 | 1.650 / 21.47 | element 6, asphere |
| 13 | -9.3863 | 0.1002 | air | asphere |
| 14 | infinity | 0.2 | 1.519 / 64.20 | filter or cover glass |
| 15 | infinity | 0.5576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.35 | 9E-03 | 2.5E-02 | -7.6E-02 | 2.19E-01 | -3.81E-01 | 3.71E-01 | -1.86E-01 | 3.6E-02 | 0 |
| 2 | 0 | 7.4E-02 | -4.8E-02 | -6.6E-02 | 1.91E-01 | -2.58E-01 | 1.7E-01 | -4.8E-02 | 4E-03 | 0 |
| 3 | 0 | 7E-03 | -6E-02 | 7.01E-01 | -4.005E+00 | 1.3613E+01 | -2.7505E+01 | 3.2899E+01 | -2.1361E+01 | 5.831E+00 |
| 4 | -8.405 | 0 | 2.11E-01 | -1.845E+00 | 6.688E+00 | -1.4564E+01 | 1.7127E+01 | -5.097E+00 | -7.031E+00 | 4.856E+00 |
| 6 | -99 | 1E-03 | -1.51E-01 | -8.19E-01 | 1.547E+00 | -2.024E+00 | 3.228E+00 | -2.592E+00 | 0 | 0 |
| 7 | 80.652 | 2.08E-01 | 1.053E+00 | -1.6708E+01 | 1.42469E+02 | -7.47274E+02 | 2.454835E+03 | -4.89883E+03 | 5.413925E+03 | -2.537E+03 |
| 8 | 99 | 1.22E-01 | 3.47E-01 | -1.35E+00 | 9.952E+00 | -3.3312E+01 | 5.9873E+01 | -5.9445E+01 | 2.5598E+01 | 0 |
| 9 | 99 | -2.6E-02 | 2.83E-01 | -7.8E-01 | 5.214E+00 | -1.6852E+01 | 3.0585E+01 | -2.9373E+01 | 1.1099E+01 | 0 |
| 10 | 3.952 | 6.4E-02 | -1.153E+00 | 3.086E+00 | -5.298E+00 | 6.16E+00 | -4.674E+00 | 2.189E+00 | -5.69E-01 | 6.2E-02 |
| 11 | 70.469 | 9.6E-02 | -7.3E-01 | 1.856E+00 | -2.874E+00 | 2.725E+00 | -1.593E+00 | 5.61E-01 | -1.1E-01 | 9E-03 |
| 12 | -99 | -1.59E-01 | 4.96E-01 | -5.85E-01 | 3.25E-01 | -7E-02 | -1.2E-02 | 9E-03 | -2E-03 | 0 |
| 13 | 0 | -2.33E-01 | 3.63E-01 | -3.75E-01 | 2.95E-01 | -1.77E-01 | 7.4E-02 | -1.9E-02 | 3E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6 | mm | 0.0224 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
