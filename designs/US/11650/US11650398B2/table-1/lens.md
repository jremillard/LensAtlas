# Miniature camera lens, 6 elements, 6.7 mm

- lens: US11650398B2/table-1
- source: US11650398B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- half_field_deg: 27.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.7 mm, with a half field of 27.7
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
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 27.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7793 | 0.3428 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.4522 | 0.12 | air | asphere |
| 3 | 2.0730 | 0.7824 | 1.55 / 56.1 | element 2, asphere |
| 4 | 11.7408 | 0.0545 | air | asphere |
| 5 | 7.3316 | 0.342 | 1.67 / 20.4 | element 3, asphere |
| 6 | 2.8606 | 0.3101 | air | asphere |
| 7 | infinity | 0.461 | air |  |
| 8 | 14.2932 | 0.2375 | 1.55 / 56.1 | element 4, asphere |
| 9 | 12.1401 | 0.8662 | air | asphere |
| 10 | -8.6492 | 0.4802 | 1.67 / 20.4 | element 5, asphere |
| 11 | -4.4132 | 0.6305 | air | asphere |
| 12 | 10.7450 | 0.3563 | 1.55 / 56.1 | element 6, asphere |
| 13 | 2.4704 | 1.0029 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.287E-03 | -1.1068E-02 | 1.2798E-02 | -9.1779E-03 | 6.2666E-03 | -4.1029E-03 | 1.8761E-03 | -4.7021E-04 | 4.7424E-05 |
| 2 | 0 | 6.8057E-03 | -5.9096E-02 | 1.1418E-01 | -1.2117E-01 | 8.2044E-02 | -3.6749E-02 | 1.0825E-02 | -1.9415E-03 | 1.6019E-04 |
| 3 | -0.1092 | 1.3962E-02 | -5.6284E-02 | 1.3401E-01 | -1.869E-01 | 1.7255E-01 | -1.0783E-01 | 4.2802E-02 | -9.4782E-03 | 8.5365E-04 |
| 4 | -8.7584 | -3.7133E-02 | 4.514E-02 | 4.7866E-03 | -8.9016E-02 | 1.0702E-01 | -5.9021E-02 | 1.666E-02 | -2.4444E-03 | 1.7285E-04 |
| 5 | 22.5959 | -3.3356E-02 | 5.0681E-02 | 3.5999E-02 | -1.6588E-01 | 1.9982E-01 | -1.1565E-01 | 3.262E-02 | -3.6421E-03 | 0 |
| 6 | 3.6925 | -2.9246E-03 | 4.0171E-02 | -8.2081E-02 | 3.2249E-01 | -8.0143E-01 | 1.1855E+00 | -1.0106E+00 | 4.6333E-01 | -8.9292E-02 |
| 8 | -30.6223 | -5.84E-02 | -6.3285E-02 | 2.2537E-01 | -4.042E-01 | 5.3056E-01 | -4.759E-01 | 2.8441E-01 | -1.0062E-01 | 1.5549E-02 |
| 9 | 58.9432 | -5.993E-02 | -8.0331E-02 | 2.7089E-01 | -5.3362E-01 | 7.3284E-01 | -6.5547E-01 | 3.6617E-01 | -1.1481E-01 | 1.5303E-02 |
| 10 | 23.155 | 2.1534E-02 | -9.8167E-02 | 1.2375E-01 | -1.3956E-01 | 1.0888E-01 | -5.7201E-02 | 1.8506E-02 | -3.2249E-03 | 2.2914E-04 |
| 11 | 0 | 3.0233E-02 | -6.7965E-02 | 5.3797E-02 | -3.3426E-02 | 1.3625E-02 | -3.918E-03 | 7.6108E-04 | -8.4729E-05 | 3.9457E-06 |
| 12 | 25.2094 | -1.5883E-01 | 2.7824E-02 | 1.3372E-02 | -9.6096E-03 | 1.9434E-03 | -8.0815E-05 | -1.9702E-05 | 2.5132E-06 | -8.6477E-08 |
| 13 | -6.2803 | -1.4524E-01 | 6.118E-02 | -1.8351E-02 | 3.6757E-03 | -4.9915E-04 | 4.2908E-05 | -2.1361E-06 | 5.387E-08 | -4.9377E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.0995 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 6.706 mm and the rays meet; with the printed ones it is
  6.61 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
