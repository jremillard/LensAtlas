# Wide-angle lens, 6 elements, 2.916 mm, f/2.4

- lens: US12681275B2/table-25
- source: US12681275B2
- example: Table 25, TABLE-US-00025 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.916
- f_number: 2.4
- half_field_deg: 76
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 10 aspheric surfaces. The focal length is 2.916 mm at f/2.4, with a half field of 76
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.791 behind surface 1, as printed in the patent.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.544 | 0.635 | 1.6936 / 49.23 | element 1 |
| 2 | 2.526 | 2.579 | air |  |
| 3 | -2.077 | 0.759 | 1.5444 / 55.82 | element 2, asphere |
| 4 | -6.564 | 0.097 | air | asphere |
| 5 | 5.157 | 1.03 | 1.8017 / 40.63 | element 3, asphere |
| 6 | -7.232 | 1.322 | air | asphere |
| 7 | 6.062 | 1.854 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -2.286 | 0.121 | air | asphere |
| 9 | -3.301 | 0.654 | 1.6700 / 19.39 | element 5, asphere |
| 10 | 33.434 | 2.823 | air | asphere |
| 11 | 4.521 | 1.811 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 10.721 | 0.243 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -2.35879 | 1.2933E-02 | -1.0848E-02 | 5.5562E-03 | -1.403E-03 | 1.3415E-04 | 3.3136E-05 | -1.4755E-05 | 2.236E-06 | -1.272E-07 |
| 4 | -80.6776 | 4.3303E-02 | -8.4961E-02 | 9.119E-02 | -6.4035E-02 | 3.1156E-02 | -1.0233E-02 | 2.1599E-03 | -2.6514E-04 | 1.4377E-05 |
| 5 | -2.60254 | 5.238E-02 | -8.2474E-02 | 9.3102E-02 | -7.1606E-02 | 3.814E-02 | -1.3627E-02 | 3.1063E-03 | -4.0818E-04 | 2.3539E-05 |
| 6 | -18.1446 | 1.2994E-02 | -3.3455E-03 | 4.0021E-03 | -4.8311E-03 | 4.4718E-03 | -2.6124E-03 | 9.2737E-04 | -1.8356E-04 | 1.5687E-05 |
| 7 | -5.3551 | 1.8326E-02 | -3.642E-03 | -3.1699E-03 | 5.7109E-03 | -5.4156E-03 | 2.5236E-03 | -5.7391E-04 | 3.4294E-05 | 4.8058E-06 |
| 8 | -4.59334 | -1.2363E-01 | 1.7795E-01 | -1.7947E-01 | 1.2055E-01 | -5.4566E-02 | 1.6129E-02 | -2.9321E-03 | 2.9014E-04 | -1.1429E-05 |
| 9 | 0.131495 | -1.614E-01 | 2.313E-01 | -2.2431E-01 | 1.5612E-01 | -7.5069E-02 | 2.4239E-02 | -4.9862E-03 | 5.8897E-04 | -3.0359E-05 |
| 10 | 90.0139 | -7.5255E-02 | 7.0839E-02 | -4.8689E-02 | 2.6992E-02 | -1.0577E-02 | 2.8112E-03 | -4.8027E-04 | 4.7577E-05 | -2.0753E-06 |
| 11 | -0.951169 | -1.4724E-02 | 2.8462E-03 | -9.0456E-04 | 2.0591E-04 | -3.029E-05 | 2.8248E-06 | -1.6129E-07 | 5.1538E-09 | -7.0225E-11 |
| 12 | 5.67151 | -1.7576E-02 | 3.61E-03 | -1.1265E-03 | 2.3505E-04 | -3.0374E-05 | 2.4359E-06 | -1.1863E-07 | 3.2102E-09 | -3.6669E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.916 | mm | 0.0117 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent puts a flat cover glass in front of the lens, 1 mm thick with a space of 0.5 mm behind
  it. It is left out here; for an object at infinity it changes nothing but the size of the front.
