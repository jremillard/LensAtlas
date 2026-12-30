# Miniature camera lens, 6 elements, 6.4 mm, f/2.46

- lens: US12044827B2/example-3
- source: US12044827B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.4
- f_number: 2.46
- half_field_deg: 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.4 mm at f/2.46, with a
half field of 22.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5788 behind surface 1, as printed in the patent.
- F-number 2.46 (focal length divided by entrance pupil diameter).
- Half field: 22.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6712 | 0.9275 | 1.55 / 56.1 | element 1, asphere |
| 2 | -64.5704 | 0.0303 | air | asphere |
| 3 | 20.8538 | 0.33 | 1.68 / 19.2 | element 2, asphere |
| 4 | 30.0973 | 0.12 | air | asphere |
| 5 | infinity | 0.0508 | air |  |
| 6 | -4.2021 | 0.279 | 1.55 / 56.1 | element 3, asphere |
| 7 | 110.6004 | 0.3179 | air | asphere |
| 8 | 234.0640 | 0.279 | 1.68 / 19.2 | element 4, asphere |
| 9 | 4.7037 | 0.8967 | air | asphere |
| 10 | 11.7089 | 0.279 | 1.55 / 56.1 | element 5, asphere |
| 11 | 3.1581 | 0.5243 | air | asphere |
| 12 | 7.7656 | 0.6945 | 1.68 / 19.2 | element 6, asphere |
| 13 | 9.1250 | 0.2746 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.5053 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.9403 | 7.8474E-02 | -5.0377E-02 | 1.6484E-01 | -3.7817E-01 | 5.4463E-01 | -4.865E-01 | 2.6189E-01 | -7.7795E-02 | 9.7526E-03 |
| 2 | -37.8763 | -5.1426E-01 | 2.769E+00 | -8.1069E+00 | 1.5561E+01 | -2.0129E+01 | 1.7312E+01 | -9.4414E+00 | 2.9384E+00 | -3.9549E-01 |
| 3 | 49.3094 | -5.5061E-01 | 2.7874E+00 | -8.1335E+00 | 1.5555E+01 | -2.0124E+01 | 1.7441E+01 | -9.6572E+00 | 3.0695E+00 | -4.2356E-01 |
| 4 | -99 | -8.1449E-02 | 8.7406E-01 | -3.0324E+00 | 5.9446E+00 | -7.5527E+00 | 6.5657E+00 | -3.8644E+00 | 1.3866E+00 | -2.2469E-01 |
| 6 | -98.7487 | 2.9717E-01 | 2.0857E-01 | -2.5915E+00 | 7.5454E+00 | -1.2736E+01 | 1.4092E+01 | -1.0029E+01 | 4.0882E+00 | -7.0578E-01 |
| 7 | -99 | 3.8668E-01 | -5.1595E-01 | -8.2652E-01 | 5.2734E+00 | -1.1338E+01 | 1.3521E+01 | -8.5761E+00 | 1.959E+00 | 2.4406E-01 |
| 8 | 50 | -4.8907E-02 | -5.0562E-01 | 1.7263E+00 | -5.8409E+00 | 1.5412E+01 | -2.6442E+01 | 2.7816E+01 | -1.663E+01 | 4.3305E+00 |
| 9 | 17.7559 | -2.824E-02 | -1.5356E-01 | 4.2576E-01 | -7.1846E-01 | 1.577E+00 | -2.5271E+00 | 2.2781E+00 | -1.083E+00 | 2.1141E-01 |
| 10 | 28.4236 | -8.3633E-02 | 2.8065E-02 | -2.9802E-02 | 5.9752E-03 | 2.2595E-02 | -1.8599E-02 | 5.9639E-03 | -8.5461E-04 | 4.3438E-05 |
| 11 | -6.3439 | -7.8305E-02 | 4.5616E-02 | -3.4752E-02 | 1.3936E-02 | -4.4714E-05 | -2.4545E-03 | 1.1084E-03 | -2.2315E-04 | 1.769E-05 |
| 12 | 6.635 | -6.6428E-02 | 3.3329E-02 | -1.3324E-02 | 9.9884E-03 | -6.7978E-03 | 2.6354E-03 | -5.6639E-04 | 6.414E-05 | -3.0171E-06 |
| 13 | -26.3478 | -7.5016E-02 | 3.139E-02 | -1.8379E-02 | 1.086E-02 | -3.9111E-03 | 7.6862E-04 | -7.5298E-05 | 2.68E-06 | 2.2734E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4 | mm | 0.119 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.678 for 1.68 / 19.2 the focal length is 6.4 mm and the rays meet; with the printed ones it is
  6.291 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
