# Miniature camera lens, 5 elements, 5.49 mm

- lens: US11372208B2/table-1
- source: US11372208B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.49
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.49 mm, with a half field of 30.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4866 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3871 | 0.7019 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.6133 | 0.2325 | air | asphere |
| 3 | -5.3665 | 0.233 | 1.64 / 23.5 | element 2, asphere |
| 4 | 6.1189 | 0.4177 | air | asphere |
| 5 | 14.8887 | 0.2592 | 1.67 / 20.4 | element 3, asphere |
| 6 | 230.6790 | 0.9207 | air | asphere |
| 7 | 3.5690 | 0.331 | 1.55 / 56.1 | element 4, asphere |
| 8 | 1.8660 | 0.2825 | air | asphere |
| 9 | 8.5103 | 0.6096 | 1.64 / 23.5 | element 5, asphere |
| 10 | 12.5793 | 0.4339 | air | asphere |
| 11 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.1264 | 4.159E-01 | -6.1728E-01 | 9.6355E-01 | -9.8614E-01 | 5.8615E-01 | -1.45221433E-01 | 0 |
| 2 | -16.8 | -1.2034E-02 | 2.7259E-02 | 2.8481E-02 | -1.0015E-01 | 1.2624E-01 | -6.8926453E-02 | 0 |
| 3 | -2.6946 | 8.4089E-03 | 1.8618E-01 | -1.8103E-01 | -3.0275E-02 | 1.4363E-01 | -9.4734793E-02 | 0 |
| 4 | -4.0913 | 2.8567E-02 | 3.7633E-01 | -7.5548E-01 | 1.5246E+00 | -1.7883E+00 | 8.84106151E-01 | 0 |
| 5 | -0.0375 | -1.7781E-01 | 1.9272E-01 | -9.8119E-02 | 2.3987E-01 | -2.8074E-01 | 9.7636216E-02 | 0 |
| 6 | -16.8 | -1.5903E-01 | 2.2526E-01 | -2.5529E-01 | 4.1229E-01 | -3.1672E-01 | 8.3066222E-02 | 0 |
| 7 | -16.8 | -2.0534E-01 | 2.9911E-02 | 5.4869E-04 | 8.6485E-03 | -4.1934E-03 | 5.6183E-04 | 0 |
| 8 | -6.7557 | -1.2732E-01 | 3.4079E-02 | -5.855E-03 | -2.9483E-04 | 4.6048E-04 | -1.13079E-04 | 9.1232E-06 |
| 9 | -1.1752 | -6.5236E-02 | 4.0104E-02 | -1.7119E-02 | 4.0871E-03 | -5.3463E-04 | 3.65912E-05 | -1.0572E-06 |
| 10 | -6 | -6.4868E-02 | 1.6621E-02 | 2.4095E-03 | -2.8267E-03 | 7.2712E-04 | -8.17E-05 | 3.51E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.49 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.484 mm and the rays meet; with
  the printed ones it is 5.346 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
