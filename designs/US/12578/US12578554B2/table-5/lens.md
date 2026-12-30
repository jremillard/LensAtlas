# Miniature camera lens, 6 elements, 5.1 mm

- lens: US12578554B2/table-5
- source: US12578554B2
- example: Table 4, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4907 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 5.29.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0296 | 0.7141 | 1.54 / 56.1 | element 1, asphere |
| 2 | 7.9137 | 0.094 | air | asphere |
| 3 | 15.6883 | 0.3181 | 1.67 / 19.2 | element 2, asphere |
| 4 | 6.5144 | 0.3541 | air | asphere |
| 5 | 29.4266 | 0.5664 | 1.54 / 56.1 | element 3, asphere |
| 6 | -10.2749 | 0.3683 | air | asphere |
| 7 | -4.5085 | 0.4222 | 1.62 / 25.9 | element 4, asphere |
| 8 | -10.0335 | 0.1705 | air | asphere |
| 9 | -66.7769 | 0.7959 | 1.54 / 56.1 | element 5, asphere |
| 10 | -3.2300 | 0.5642 | air | asphere |
| 11 | 9.7068 | 0.8038 | 1.54 / 55.7 | element 6, asphere |
| 12 | 1.7651 | 0.5781 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3404 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.0058E-03 | 1.3857E-01 | -1.0217E+00 | 4.7516E+00 | -1.4749E+01 | 3.1797E+01 | -4.8808E+01 | 5.4041E+01 | -4.3256E+01 | 2.4788E+01 | -9.9124E+00 | 2.6263E+00 | -4.1427E-01 | 2.9448E-02 |
| 2 | 0 | -3.066E-02 | -1.6099E-01 | 1.7499E+00 | -9.8477E+00 | 3.5741E+01 | -8.8764E+01 | 1.558E+02 | -1.9657E+02 | 1.7906E+02 | -1.1677E+02 | 5.3175E+01 | -1.6063E+01 | 2.8926E+00 | -2.3509E-01 |
| 3 | 0 | -6.75E-02 | 2.9353E-01 | -2.2046E+00 | 1.2042E+01 | -4.3751E+01 | 1.0998E+02 | -1.9646E+02 | 2.5269E+02 | -2.3439E+02 | 1.5515E+02 | -7.1367E+01 | 2.1636E+01 | -3.8799E+00 | 3.1113E-01 |
| 4 | 0 | -1.1842E-02 | -1.5932E-01 | 2.1233E+00 | -1.4373E+01 | 6.4574E+01 | -2.0117E+02 | 4.4488E+02 | -7.0663E+02 | 8.0713E+02 | -6.5605E+02 | 3.6963E+02 | -1.3698E+02 | 2.9979E+01 | -2.9305E+00 |
| 5 | 0 | -7.0564E-02 | 3.9279E-01 | -4.0015E+00 | 2.5055E+01 | -1.0534E+02 | 3.0919E+02 | -6.4911E+02 | 9.8683E+02 | -1.0881E+03 | 8.6125E+02 | -4.768E+02 | 1.7524E+02 | -3.8406E+01 | 3.7988E+00 |
| 6 | 0 | -5.2039E-02 | -8.1744E-02 | 5.3194E-01 | -2.5878E+00 | 8.2545E+00 | -1.8249E+01 | 2.883E+01 | -3.3057E+01 | 2.7602E+01 | -1.6618E+01 | 7.0246E+00 | -1.9766E+00 | 3.3209E-01 | -2.5166E-02 |
| 7 | 0 | -8.0329E-02 | 1.019E-01 | -7.6157E-01 | 3.3696E+00 | -9.688E+00 | 1.9218E+01 | -2.7136E+01 | 2.7704E+01 | -2.051E+01 | 1.0908E+01 | -4.0625E+00 | 1.0059E+00 | -1.4874E-01 | 9.936E-03 |
| 8 | 0 | -9.2254E-02 | -3.9432E-02 | 2.6163E-01 | -6.88E-01 | 1.3044E+00 | -1.7884E+00 | 1.7791E+00 | -1.2921E+00 | 6.8408E-01 | -2.6063E-01 | 6.9424E-02 | -1.2239E-02 | 1.28E-03 | -6.0005E-05 |
| 9 | 0 | -7.2249E-02 | 1.4588E-02 | -1.5058E-01 | 7.4509E-01 | -1.8454E+00 | 2.923E+00 | -3.1804E+00 | 2.442E+00 | -1.3346E+00 | 5.161E-01 | -1.3796E-01 | 2.4235E-02 | -2.5158E-03 | 1.1685E-04 |
| 10 | 0 | -2.4102E-02 | 6.2114E-03 | 1.9047E-02 | -2.9665E-02 | 3.0328E-02 | -2.1085E-02 | 1.0027E-02 | -3.3684E-03 | 8.19E-04 | -1.4492E-04 | 1.8318E-05 | -1.5708E-06 | 8.1787E-08 | -1.9455E-09 |
| 11 | 0 | -1.5262E-01 | 4.4138E-02 | 6.6808E-03 | -1.2506E-02 | 6.2708E-03 | -1.8941E-03 | 3.8847E-04 | -5.6409E-05 | 5.8839E-06 | -4.3934E-07 | 2.2969E-08 | -7.999E-10 | 1.6692E-11 | -1.5808E-13 |
| 12 | -1 | -1.5E-01 | 6.5774E-02 | -2.3351E-02 | 6.3124E-03 | -1.2713E-03 | 1.8749E-04 | -1.9839E-05 | 1.4521E-06 | -6.7341E-08 | 1.4051E-09 | 3.3887E-11 | -3.1594E-12 | 8.4312E-14 | -8.387E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.139 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.544 for 1.54 / 56.1, 1.615 for 1.62 / 25.9 the focal length is 5.107 mm and the rays meet; with
  the printed ones it is 5.228 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
