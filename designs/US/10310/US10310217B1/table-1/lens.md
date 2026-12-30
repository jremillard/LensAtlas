# Miniature camera lens, 6 elements, 4.439 mm, f/2.2

- lens: US10310217B1/table-1
- source: US10310217B1
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.439
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.439 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.25 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.685 | 0.564 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 15.427 | 0.062 | air | asphere |
| 3 | 8.644 | 0.311 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.026 | 0.438 | air | asphere |
| 5 | -24.145 | 0.307 | 1.7130 / 53.87 | element 3, asphere |
| 6 | -6.652 | 0.322 | air | asphere |
| 7 | -5.566 | 0.433 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -15.675 | 0.371 | air | asphere |
| 9 | 2.831 | 0.691 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -13.133 | 0.635 | air | asphere |
| 11 | -1.363 | 0.268 | 1.7130 / 53.87 | element 6, asphere |
| 12 | -6.314 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.27959 | 4.0231E-03 | 6.7026E-03 | -3.0338E-02 | -2.1444E-05 | 6.3824E-03 | 1.8449E-02 | -2.5665E-02 |
| 2 | 132.11 | -1.1638E-01 | 1.201E-01 | -4.5469E-02 | -5.2764E-02 | 8.1911E-03 | 1.8625E-02 | -1.017E-02 |
| 3 | 54.28 | -1.3949E-01 | 1.9491E-01 | -6.5021E-02 | -3.8726E-02 | -1.3055E-03 | 1.5698E-02 | 4.7173E-04 |
| 4 | 4.8595 | -5.7717E-02 | 1.0055E-01 | -3.0172E-02 | 5.9569E-03 | -2.8337E-02 | 5.2118E-02 | -2.6301E-02 |
| 5 | 0 | -1.0762E-01 | -1.8981E-02 | -9.4855E-03 | -2.1024E-02 | 5.0514E-02 | 5.0887E-03 | -7.104E-03 |
| 6 | -5.6896 | -8.7026E-02 | -3.3485E-02 | 1.0429E-02 | 1.8292E-02 | -1.1256E-02 | 4.764E-03 | 1.9431E-03 |
| 7 | -104.15 | -1.097E-01 | 7.6186E-02 | -1.2382E-02 | -1.5683E-03 | 1.3886E-03 | -1.4194E-03 | 3.0746E-04 |
| 8 | -141.9 | -1.118E-01 | 6.0513E-02 | -2.2447E-03 | -2.334E-03 | -3.1233E-04 | 1.2931E-04 | 3.024E-06 |
| 9 | -4.6012 | -6.5164E-02 | 4.4634E-03 | 1.0445E-04 | -9.7313E-04 | 5.9229E-04 | -1.8911E-04 | 2.2656E-05 |
| 10 | 0 | 2.3954E-02 | -2.9799E-02 | 9.1089E-03 | -1.555E-03 | 1.7148E-04 | -1.5417E-05 | 7.7199E-07 |
| 11 | -1.8335 | 2.0645E-02 | -1.5844E-02 | 5.8113E-03 | -9.9054E-04 | 8.9633E-05 | -4.2272E-06 | 8.3204E-08 |
| 12 | -5.251 | 7.0971E-03 | -8.0487E-03 | 2.6524E-03 | -5.1374E-04 | 5.2471E-05 | -2.6792E-06 | 5.8379E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.439 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
