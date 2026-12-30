# Miniature camera lens, 7 elements, 4.008 mm, f/2.05

- lens: US10359605B2/table-1
- source: US10359605B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.008
- f_number: 2.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.008 mm at f/2.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.076 behind surface 1, as printed in the patent.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.994.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.746 | 0.18 | 1.6713 / 19.24 | element 1, asphere |
| 2 | 2.294 | 0.128 | air | asphere |
| 3 | 3.517 | 0.467 | 1.5445 / 55.99 | element 2, asphere |
| 4 | 160.702 | 0.08 | air | asphere |
| 5 | 1.939 | 0.304 | 1.7225 / 29.23 | element 3, asphere |
| 6 | 2.141 | 0.448 | air | asphere |
| 7 | 7.316 | 0.524 | 1.6713 / 19.24 | element 4, asphere |
| 8 | 4.674 | 0.351 | air | asphere |
| 9 | -9.097 | 1.049 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -1.056 | 0.02 | air | asphere |
| 11 | 7.576 | 0.224 | 1.5352 / 56.12 | element 6, asphere |
| 12 | 4.455 | 0.1 | air | asphere |
| 13 | 4.066 | 0.603 | 1.5352 / 56.12 | element 7, asphere |
| 14 | 1.170 | 1.154 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 16 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.78303 | -2.244E-02 | -1.0515E-02 | 7.7985E-03 | 6.2011E-03 | -7.0352E-03 | 3.1292E-03 | 0 |
| 2 | -1.6902 | -1.3113E-02 | -1.9052E-03 | 2.3629E-03 | 2.0662E-03 | -2.015E-03 | 1.4137E-03 | 0 |
| 3 | -6.435 | -1.6181E-02 | -1.8356E-02 | -1.7784E-02 | -6.2105E-03 | 2.1401E-03 | -7.943E-03 | 0 |
| 4 | 0 | -5.9085E-02 | -2.3987E-02 | -8.2463E-03 | -2.7251E-03 | 1.4593E-04 | -2.4321E-03 | 5.7229E-05 |
| 5 | 0 | -2.7434E-03 | 8.5838E-03 | 3.1393E-03 | -4.3964E-03 | 5.2871E-04 | 4.3867E-04 | -2.0591E-04 |
| 6 | 0 | 2.5453E-04 | 1.3706E-02 | 4.9248E-03 | -1.0877E-03 | -3.4965E-03 | 6.1073E-04 | -3.1389E-04 |
| 7 | 2.0577 | -1.0944E-01 | -1.366E-02 | -1.1602E-02 | 5.8718E-03 | 6.1076E-03 | 1.0665E-03 | -2.0581E-03 |
| 8 | 9.1115 | -6.9886E-02 | -7.0558E-03 | -9.7255E-05 | -8.2961E-04 | -1.5707E-04 | 0 | 0 |
| 9 | -4.5641 | 2.9216E-03 | 1.6732E-02 | -7.6534E-03 | -2.1926E-04 | 3.6808E-04 | 0 | 0 |
| 10 | -3.048 | -6.8164E-02 | 1.8906E-02 | -1.74E-03 | 6.1307E-04 | 0 | 0 | 0 |
| 11 | 8.8711 | -2.2309E-02 | 1.4779E-03 | 8.3836E-05 | -9.8611E-06 | 0 | 0 | 0 |
| 12 | -0.71305 | -1.4111E-03 | -5.48E-05 | -2.0802E-05 | -4.5979E-06 | 0 | 0 | 0 |
| 13 | -0.98577 | -3.101E-04 | -2.4214E-04 | -1.203E-05 | 1.8472E-06 | 0 | 0 | 0 |
| 14 | -5.1612 | -9.1666E-03 | 2.0329E-03 | -2.0739E-04 | 7.6381E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.008 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
