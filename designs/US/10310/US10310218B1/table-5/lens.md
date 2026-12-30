# Miniature camera lens, 6 elements, 4.304 mm, f/2.2

- lens: US10310218B1/table-5
- source: US10310218B1
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.304
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.304 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.757 | 0.475 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 4.954 | 0.077 | air | asphere |
| 3 | 5.896 | 0.319 | 1.9020 / 25.10 | element 2, asphere |
| 4 | 3.360 | 0.389 | air | asphere |
| 5 | 36.460 | 0.532 | 1.7130 / 53.87 | element 3, asphere |
| 6 | -4.608 | 0.33 | air | asphere |
| 7 | -4.442 | 0.36 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -10.767 | 0.354 | air | asphere |
| 9 | 2.884 | 0.553 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -46.080 | 0.83 | air | asphere |
| 11 | -1.384 | 0.199 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -24.954 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.222 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.15599 | 1.4304E-02 | -8.3779E-03 | -1.6523E-03 | 1.6838E-02 | -3.8166E-03 | 5.5299E-03 | -4.3663E-03 |
| 2 | 15.055 | -1.5383E-01 | 1.1856E-01 | -1.7541E-02 | -2.2992E-02 | 1.411E-02 | 5.6727E-03 | -1.1244E-02 |
| 3 | 23.086 | -1.5439E-01 | 1.6208E-01 | -6.024E-02 | -2.0726E-02 | 1.1037E-02 | 8.479E-03 | -1.0309E-02 |
| 4 | 5.2555 | -5.3869E-02 | 8.7618E-02 | -2.9727E-02 | 9.0919E-03 | -4.0186E-02 | 4.1101E-02 | -1.2159E-02 |
| 5 | 0 | -4.947E-02 | -7.4381E-03 | -7.3736E-03 | -1.4993E-02 | 2.2671E-02 | -3.0083E-02 | 1.3953E-02 |
| 6 | -1.6148 | -6.5351E-02 | -1.8262E-02 | 1.5346E-04 | 2.949E-03 | -1.2771E-02 | 9.1556E-03 | -2.8854E-03 |
| 7 | -40.986 | -1.2715E-01 | 7.3573E-02 | -1.2962E-02 | -2.8512E-04 | 2.3227E-03 | -1.3146E-03 | 1.8299E-04 |
| 8 | -32.607 | -1.1925E-01 | 5.9953E-02 | -1.076E-03 | -2.0323E-03 | -2.8984E-04 | 1.144E-04 | -5.4492E-06 |
| 9 | -2.4529 | -6.443E-02 | 3.7391E-04 | -3.2788E-04 | -1.0771E-03 | 5.6556E-04 | -1.8363E-04 | 1.3998E-05 |
| 10 | -1733.9 | 3.7187E-02 | -3.1616E-02 | 8.9492E-03 | -1.5686E-03 | 1.7716E-04 | -1.5493E-05 | 9.6535E-07 |
| 11 | -1.6392 | 2.2581E-02 | -1.5565E-02 | 5.8345E-03 | -9.8789E-04 | 8.9973E-05 | -4.2219E-06 | 6.8859E-08 |
| 12 | -295.1 | 4.4601E-03 | -8.3337E-03 | 2.6736E-03 | -5.0965E-04 | 5.2744E-05 | -2.6725E-06 | 5.6497E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.304 | mm | 0.0172 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
