# Miniature camera lens, 10 elements, 7.2 mm

- lens: US12124008B2/table-22
- source: US12124008B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.2
- half_field_deg: 40.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 10 elements and 20 aspheric surfaces. The focal length is 7.2 mm, with a half
field of 40.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7098 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5540 | 0.8979 | 1.55 / 56.1 | element 1, asphere |
| 2 | 8.8470 | 0.0969 | air | asphere |
| 3 | 17.6841 | 0.31 | 1.67 / 20.4 | element 2, asphere |
| 4 | 19.8306 | 0.04 | air | asphere |
| 5 | 8.6301 | 0.28 | 1.68 / 19.2 | element 3, asphere |
| 6 | 5.0483 | 0.3777 | air | asphere |
| 7 | 251.5401 | 0.5703 | 1.55 / 56.1 | element 4, asphere |
| 8 | -8.9949 | 0.1735 | air | asphere |
| 9 | -7.6451 | 0.341 | 1.67 / 20.4 | element 5, asphere |
| 10 | -46.0973 | 0.158 | air | asphere |
| 11 | 37.6070 | 0.3632 | 1.65 / 23.5 | element 6, asphere |
| 12 | -22.9680 | 0.1514 | air | asphere |
| 13 | -5.4197 | 0.3611 | 1.65 / 23.5 | element 7, asphere |
| 14 | -6.5068 | 0.105 | air | asphere |
| 15 | -25.9484 | 0.36 | 1.65 / 23.5 | element 8, asphere |
| 16 | -21.8161 | 0.4714 | air | asphere |
| 17 | 8.5430 | 0.6521 | 1.55 / 56.1 | element 9, asphere |
| 18 | -53.2273 | 1.0333 | air | asphere |
| 19 | -17.1038 | 0.6146 | 1.54 / 55.7 | element 10, asphere |
| 20 | 3.3745 | 0.565 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2806 | 1.0235E-02 | -2.3439E-04 | 1.5776E-03 | -1.4176E-03 | 7.6925E-04 | -2.4454E-04 | 4.1307E-05 | -2.3974E-06 | -1.5193E-07 |
| 2 | -1.5951 | -4.9767E-03 | 1.1763E-03 | 2.3638E-03 | -4.0961E-03 | 3.8001E-03 | -2.1495E-03 | 7.5732E-04 | -1.5559E-04 | 1.4139E-05 |
| 3 | 89.2641 | 8.3657E-04 | 3.2879E-03 | -5.7111E-03 | 7.5814E-03 | -6.5583E-03 | 3.4873E-03 | -1.0771E-03 | 1.6787E-04 | -9.1864E-06 |
| 4 | 87.6103 | 1.1825E-02 | -1.0754E-02 | 6.4093E-03 | 2.9761E-03 | -1.1131E-02 | 1.0343E-02 | -4.7056E-03 | 1.0594E-03 | -9.2812E-05 |
| 5 | 6.2896 | -9.0515E-03 | -4.2827E-03 | 1.0332E-03 | 1.423E-02 | -2.3811E-02 | 1.9178E-02 | -8.3652E-03 | 1.8825E-03 | -1.7016E-04 |
| 6 | -1.9478 | -8.3204E-03 | -7.8541E-04 | 1.6588E-02 | -2.6952E-02 | 2.8781E-02 | -1.9239E-02 | 8.0138E-03 | -1.8912E-03 | 1.9382E-04 |
| 7 | 95.7783 | -8.7127E-03 | -4.5638E-03 | 2.4453E-03 | -2.0167E-03 | 8.2017E-04 | -6.3206E-05 | 5.1023E-05 | -2.932E-05 | 2.6527E-06 |
| 8 | 1.6864 | -7.3521E-03 | -1.5995E-02 | 1.7852E-02 | -1.9831E-02 | 1.4704E-02 | -7.2529E-03 | 2.4525E-03 | -5.1093E-04 | 4.5551E-05 |
| 9 | -4.9421 | -1.5478E-02 | -2.4479E-02 | 2.8971E-02 | -3.2137E-02 | 2.5525E-02 | -1.4358E-02 | 5.5223E-03 | -1.2768E-03 | 1.2908E-04 |
| 10 | 80.8756 | -2.619E-02 | -6.0791E-04 | -1.1227E-02 | 1.8882E-02 | -1.6865E-02 | 8.6786E-03 | -2.5899E-03 | 4.1826E-04 | -2.8071E-05 |
| 11 | 89.8732 | -4.8116E-02 | 2.2866E-02 | -2.991E-02 | 2.6015E-02 | -1.4301E-02 | 4.8778E-03 | -1.0656E-03 | 1.6824E-04 | -2.0139E-05 |
| 12 | 41.4984 | -4.1984E-02 | 2.3021E-02 | -2.6195E-02 | 2.0973E-02 | -1.0337E-02 | 3.1737E-03 | -5.9597E-04 | 6.6289E-05 | -4.1598E-06 |
| 13 | 2.5827 | -5.6809E-04 | 2.3436E-03 | -4.2923E-03 | 4.2884E-03 | -2.4811E-03 | 8.582E-04 | -1.7534E-04 | 1.9523E-05 | -9.1305E-07 |
| 14 | -2.3941 | 7.811E-03 | -1.4541E-02 | 1.0939E-02 | -4.2348E-03 | 9.6277E-04 | -1.3584E-04 | 1.1895E-05 | -5.969E-07 | 1.2888E-08 |
| 15 | 39.2557 | 7.8645E-03 | -1.5902E-02 | 9.3365E-03 | -2.7851E-03 | 4.6754E-04 | -4.4347E-05 | 2.1792E-06 | -3.9208E-08 | -2.6896E-10 |
| 16 | 41.6032 | 3.0691E-03 | -5.8666E-03 | 3.2153E-03 | -9.4292E-04 | 1.6202E-04 | -1.6859E-05 | 1.039E-06 | -3.3958E-08 | 4.1613E-10 |
| 17 | 3.9084 | -1.4077E-02 | -1.1698E-03 | 1.0545E-04 | 1.9673E-04 | -8.9939E-05 | 2.1063E-05 | -3.3538E-06 | 3.7313E-07 | -2.6715E-08 |
| 18 | 41.7202 | -5.5976E-03 | 3.5004E-04 | -1.0176E-03 | 4.4216E-04 | -8.6349E-05 | 9.228E-06 | -5.5735E-07 | 1.7883E-08 | -2.3744E-10 |
| 19 | 4.3081 | -6.0297E-02 | 2.3471E-02 | -7.058E-03 | 1.5036E-03 | -2.1023E-04 | 1.8896E-05 | -1.035E-06 | 2.6406E-08 | 5.0615E-10 |
| 20 | -12.0292 | -3.219E-02 | 1.2541E-02 | -3.6364E-03 | 7.6479E-04 | -1.1671E-04 | 1.298E-05 | -1.0543E-06 | 6.2307E-08 | -2.6439E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.2 | mm | 0.12 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the
  focal length is 7.199 mm and the rays meet; with the printed ones it is 7.09 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
