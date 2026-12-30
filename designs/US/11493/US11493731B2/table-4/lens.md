# Miniature camera lens, 6 elements, 4.25 mm

- lens: US11493731B2/table-4
- source: US11493731B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4083 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.64.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6645 | 0.6386 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.9268 | 0.04 | air | asphere |
| 3 | 3.2793 | 0.2317 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.0456 | 0.1677 | air | asphere |
| 5 | 11.9923 | 0.3647 | 1.55 / 56.1 | element 3, asphere |
| 6 | -17.4092 | 0.2098 | air | asphere |
| 7 | -9.2164 | 0.3767 | 1.67 / 20.4 | element 4, asphere |
| 8 | -171.5767 | 0.3072 | air | asphere |
| 9 | -2.8772 | 0.4456 | 1.65 / 23.5 | element 5, asphere |
| 10 | -1.5782 | 0.9849 | air | asphere |
| 11 | -2.3305 | 0.3017 | 1.54 / 55.7 | element 6, asphere |
| 12 | 8.1410 | 0.2226 | air | asphere |
| 13 | infinity | 0.325 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.3088 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.2513 | -1.1184E-02 | 5.1782E-02 | -2.5022E-01 | 7.1557E-01 | -1.3117E+00 | 1.5444E+00 | -1.1326E+00 | 4.7187E-01 | -8.5638E-02 |
| 2 | 0.8501 | -4.3784E-02 | 1.8319E-01 | -3.62E-01 | 5.961E-01 | -9.3667E-01 | 1.3322E+00 | -1.3467E+00 | 7.8162E-01 | -1.965E-01 |
| 3 | 0.3549 | -1.1388E-01 | 1.9106E-01 | -2.1074E-01 | -3.2807E-02 | 5.1666E-01 | -6.9159E-01 | 3.2866E-01 | 2.8481E-02 | -6.2094E-02 |
| 4 | 2.6788 | -1.1689E-01 | -1.8656E-03 | 2.0306E-01 | -1.0068E+00 | 2.0632E+00 | -2.1128E+00 | 6.37E-01 | 6.7058E-01 | -4.9591E-01 |
| 5 | 94.8898 | -9.7763E-04 | 8.6436E-02 | -7.5448E-01 | 3.3367E+00 | -9.004E+00 | 1.4983E+01 | -1.5041E+01 | 8.5525E+00 | -2.143E+00 |
| 6 | -83.0008 | -3.368E-02 | 1.2347E-02 | 9.5261E-02 | -7.0547E-01 | 2.3616E+00 | -4.4596E+00 | 4.8266E+00 | -2.7598E+00 | 6.3442E-01 |
| 7 | 71.3057 | -1.564E-01 | -7.5555E-03 | 1.5827E-01 | -6.6553E-01 | 1.4078E+00 | -1.4359E+00 | 3.6147E-01 | 4.4984E-01 | -2.7523E-01 |
| 8 | -22.8549 | -1.1128E-01 | -1.1278E-01 | 4.6103E-01 | -1.2177E+00 | 1.9487E+00 | -1.9765E+00 | 1.2839E+00 | -5.0157E-01 | 9.2201E-02 |
| 9 | 3.6181 | 5.5757E-02 | -3.0663E-01 | 1.1007E+00 | -2.6069E+00 | 4.0393E+00 | -4.2218E+00 | 2.8469E+00 | -1.1087E+00 | 1.8754E-01 |
| 10 | -1.3695 | 6.324E-02 | -1.4705E-01 | 3.5045E-01 | -4.4992E-01 | 3.4722E-01 | -1.668E-01 | 4.8106E-02 | -7.4574E-03 | 4.6E-04 |
| 11 | -7.6924 | -9.9404E-03 | 3.2747E-03 | -1.869E-03 | 1.0433E-03 | -3.3725E-04 | 6.5744E-05 | -7.6814E-06 | 4.9496E-07 | -1.353E-08 |
| 12 | 5.5286 | -2.0594E-02 | 2.1657E-03 | -1.0021E-03 | 4.1001E-04 | -1.1587E-04 | 1.982E-05 | -2.0602E-06 | 1.2224E-07 | -3.163E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.0717 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.669 for 1.67 / 20.4 the focal length is 4.249 mm
  and the rays meet; with the printed ones it is 4.186 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
