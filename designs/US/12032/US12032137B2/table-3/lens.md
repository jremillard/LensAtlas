# Camera lens, 5 elements, 17.35 mm

- lens: US12032137B2/table-3
- source: US12032137B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.35
- half_field_deg: 14.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 17.35 mm, with a half field of 14.15
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7214 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 14.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.5001 | 1.8 | 1.54 / 56.1 | element 1, asphere |
| 2 | -10.3032 | 0.164 | air | asphere |
| 3 | -22.5216 | 0.788 | 1.62 / 25.9 | element 2, asphere |
| 4 | 3.8245 | 0.838 | air | asphere |
| 5 | 6.2567 | 0.8955 | 1.68 / 19.2 | element 3, asphere |
| 6 | -148.6229 | 0.04 | air | asphere |
| 7 | 22.2764 | 1.0272 | 1.62 / 25.9 | element 4, asphere |
| 8 | 4.9115 | 2.5132 | air | asphere |
| 9 | 4.9257 | 0.8287 | 1.54 / 56.1 | element 5, asphere |
| 10 | 5.4916 | 7.0647 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3434 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.9876 | 1.6341E-03 | -9.2387E-06 | 1.9395E-05 | -1.2239E-05 | 2.7753E-06 | -2.9732E-07 | 5.3972E-09 | 9.7543E-10 | -4.2387E-11 |
| 2 | -8.4049 | 1.506E-03 | 1.252E-03 | -8.6306E-04 | 3.285E-04 | -8.1103E-05 | 1.2303E-05 | -1.0914E-06 | 5.1781E-08 | -1.0126E-09 |
| 3 | 6.764 | -1.3399E-02 | 5.4673E-03 | -1.3668E-03 | 3.2918E-04 | -7.6835E-05 | 1.2818E-05 | -1.2554E-06 | 6.3548E-08 | -1.2792E-09 |
| 4 | -2.1983 | -1.8167E-02 | 3.8502E-03 | 4.2505E-04 | -2.4608E-04 | -1.6472E-05 | 2.3113E-05 | -4.8172E-06 | 4.0746E-07 | -1.1327E-08 |
| 5 | -9.5482 | 7.3228E-03 | -6.6525E-03 | 2.8144E-03 | -6.1889E-04 | -2.9824E-05 | 4.0674E-05 | -7.7783E-06 | 5.5832E-07 | -7.7084E-09 |
| 6 | 99 | 1.4315E-02 | -3.6085E-02 | 3.6702E-02 | -2.2122E-02 | 8.2861E-03 | -1.975E-03 | 2.9305E-04 | -2.4778E-05 | 9.1455E-07 |
| 7 | 99 | 1.1373E-03 | -3.0092E-02 | 3.7969E-02 | -2.4462E-02 | 9.5489E-03 | -2.3449E-03 | 3.5504E-04 | -3.0296E-05 | 1.1093E-06 |
| 8 | 1.5182 | -1.029E-02 | 5.2994E-03 | -1.2481E-04 | -9.5549E-04 | 6.8164E-04 | -2.5483E-04 | 5.4502E-05 | -6.2008E-06 | 2.8076E-07 |
| 9 | -5.0389 | -6.1151E-03 | 1.2154E-04 | 4.4523E-04 | -2.7848E-04 | 1.1932E-04 | -3.2882E-05 | 5.538E-06 | -5.1585E-07 | 2.0272E-08 |
| 10 | -15.3324 | 3.8806E-04 | -2.2347E-03 | 1.0855E-03 | -4.0385E-04 | 1.1788E-04 | -2.3967E-05 | 3.1014E-06 | -2.2517E-07 | 6.8575E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.35 | mm | 0.684 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.1,
  1.619 for 1.62 / 25.9 the focal length is 17.39 mm and the rays meet; with the printed ones it is
  18 mm. These finer indices are those of common plastics and glasses with the same Abbe number, our
  choice.
