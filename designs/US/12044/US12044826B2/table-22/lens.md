# Miniature camera lens, 5 elements, 5 mm, f/2.03

- lens: US12044826B2/table-22
- source: US12044826B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.03
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly having specified relationship of focal length to field of view". It has 5 elements and 10
aspheric surfaces. The focal length is 5 mm at f/2.03, with a half field of 41.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3361 behind surface 1, as printed in the patent.
- F-number 2.03 (focal length divided by entrance pupil diameter).
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2315 | 0.7727 | 1.55 / 56.1 | element 1, asphere |
| 2 | -375.8174 | 0.1016 | air | asphere |
| 3 | 11.8849 | 0.2474 | 1.67 / 19.2 | element 2, asphere |
| 4 | 3.4804 | 0.5103 | air | asphere |
| 5 | -13.4502 | 0.5855 | 1.57 / 38.0 | element 3, asphere |
| 6 | -6.9780 | 0.9288 | air | asphere |
| 7 | 14.6070 | 0.6253 | 1.55 / 56.1 | element 4, asphere |
| 8 | -4.4396 | 0.9556 | air | asphere |
| 9 | 3.7394 | 0.35 | 1.54 / 55.9 | element 5, asphere |
| 10 | 1.2655 | 0.4056 | air | asphere |
| 11 | infinity | 0.2963 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3608 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.5765 | 2.299E-03 | 4.7846E-03 | -7.8713E-03 | -9.2307E-03 | 3.8825E-02 | -5.3697E-02 | 3.7746E-02 | -1.3623E-02 | 1.9971E-03 |
| 2 | -99 | -1.7434E-02 | 3.6687E-02 | -6.4461E-02 | 9.4895E-02 | -1.2797E-01 | 1.3494E-01 | -9.7909E-02 | 4.2209E-02 | -8.0243E-03 |
| 3 | 93.5608 | -3.0356E-02 | 7.4809E-02 | -8.32E-02 | 6.258E-02 | -3.3985E-02 | 3.1984E-02 | -4.0705E-02 | 2.8401E-02 | -7.7507E-03 |
| 4 | 6.3454 | -3.2769E-02 | 5.7992E-02 | -9.0202E-02 | 1.4415E-01 | -2.3011E-01 | 2.8526E-01 | -2.296E-01 | 1.048E-01 | -2.0369E-02 |
| 5 | 81.3754 | -5.2249E-02 | -2.1828E-02 | 7.7423E-02 | -2.3772E-01 | 4.4408E-01 | -5.5051E-01 | 4.3293E-01 | -1.9574E-01 | 3.9139E-02 |
| 6 | 9.0701 | -4.3915E-02 | -1.9338E-02 | 4.789E-02 | -9.6829E-02 | 1.2187E-01 | -9.8886E-02 | 4.9788E-02 | -1.4172E-02 | 1.7577E-03 |
| 7 | -99 | -5.7936E-03 | -8.3547E-03 | 2.1691E-03 | -2.9441E-03 | 2.5907E-03 | -1.1898E-03 | 2.88E-04 | -3.4648E-05 | 1.6408E-06 |
| 8 | 0.0928 | 2.5066E-03 | 2.0162E-03 | -6.6838E-03 | 4.028E-03 | -1.0875E-03 | 1.3669E-04 | -3.8635E-06 | -7.3288E-07 | 5.2639E-08 |
| 9 | -99 | -1.7315E-01 | 5.9718E-02 | -9.6893E-03 | 8.2414E-04 | -2.7963E-05 | -1.0294E-06 | 1.3561E-07 | -4.9218E-09 | 6.4379E-11 |
| 10 | -7.4502 | -6.1222E-02 | 1.7338E-02 | -2.6787E-03 | 2.2517E-04 | -6.4645E-06 | -5.4263E-07 | 5.8065E-08 | -2.0648E-09 | 2.6422E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.135 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.545 for 1.55 / 56.1, 1.567 for 1.57 / 38.0, 1.671 for 1.67 / 19.2 the focal length is 5.002 mm
  and the rays meet; with the printed ones it is 4.876 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
