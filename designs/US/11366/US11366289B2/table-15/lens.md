# Miniature camera lens, 7 elements, 5.13 mm, f/1.39

- lens: US11366289B2/table-15
- source: US11366289B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.13
- f_number: 1.39
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.13 mm at f/1.39, with a
half field of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2479 behind surface 1, as printed in the patent.
- F-number 1.39 (focal length divided by entrance pupil diameter).
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2239 | 0.3342 | 1.57 / 37.32 | element 1, asphere |
| 2 | 2.9650 | 0.1922 | air | asphere |
| 3 | 3.1571 | 0.8585 | 1.55 / 56.11 | element 2, asphere |
| 4 | -21.1793 | 0.05 | air | asphere |
| 5 | 2.9538 | 0.3025 | 1.68 / 19.25 | element 3, asphere |
| 6 | 2.0586 | 0.6241 | air | asphere |
| 7 | -1403.4309 | 0.8827 | 1.55 / 56.11 | element 4, asphere |
| 8 | -4.6648 | 0.2348 | air | asphere |
| 9 | -2.0969 | 0.4908 | 1.68 / 19.25 | element 5, asphere |
| 10 | -3.1123 | 0.0868 | air | asphere |
| 11 | 2.0451 | 0.6522 | 1.55 / 56.11 | element 6, asphere |
| 12 | 2.7722 | 0.9198 | air | asphere |
| 13 | 2.3070 | 0.5303 | 1.54 / 55.74 | element 7, asphere |
| 14 | 1.5810 | 0.4321 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.17 | filter or cover glass |
| 16 | infinity | 0.4989 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.6985 | -2.0854E-02 | -8.0831E-04 | -1.8132E-03 | 3.5659E-03 | -3.3938E-03 | 1.6956E-03 | -4.6598E-04 | 6.8603E-05 | -4.2617E-06 |
| 2 | -0.6304 | -4.5213E-02 | -1.6654E-03 | -8.4747E-03 | 1.4444E-02 | -1.0938E-02 | 5.0068E-03 | -1.3733E-03 | 2.063E-04 | -1.2932E-05 |
| 3 | -0.0046 | -1.9475E-02 | -9.8157E-03 | 5.4764E-04 | 1.7902E-03 | -8.2825E-04 | 4.428E-04 | -1.9156E-04 | 3.8828E-05 | -2.7304E-06 |
| 4 | 76.3747 | -6.6542E-03 | 1.0419E-02 | -2.4851E-02 | 2.16E-02 | -1.0377E-02 | 2.863E-03 | -4.1673E-04 | 2.1504E-05 | 7.5462E-07 |
| 5 | 0.0032 | -5.7219E-02 | 2.9099E-02 | -3.1499E-02 | 2.5872E-02 | -1.4104E-02 | 4.9552E-03 | -1.1074E-03 | 1.4932E-04 | -9.4859E-06 |
| 6 | 0.0001 | -6.3383E-02 | 2.4119E-02 | -1.6676E-02 | 8.5313E-03 | -2.6121E-03 | 3.2208E-05 | 2.4377E-04 | -6.8724E-05 | 6.0634E-06 |
| 7 | -99 | -1.5641E-02 | 8.9206E-03 | -1.5147E-02 | 1.3898E-02 | -7.5457E-03 | 2.0576E-03 | -1.332E-04 | -6.121E-05 | 1.0528E-05 |
| 8 | -0.9198 | -3.5153E-02 | -1.2177E-03 | 1.4659E-02 | -1.5921E-02 | 1.1818E-02 | -5.8374E-03 | 1.7243E-03 | -2.7423E-04 | 1.8034E-05 |
| 9 | -0.9953 | 3.4563E-02 | -4.0932E-02 | 3.8945E-02 | -1.6231E-02 | 2.5313E-03 | 4.7075E-04 | -2.6517E-04 | 4.1745E-05 | -2.3479E-06 |
| 10 | -0.7299 | -7.2687E-03 | -8.5894E-03 | 1.8032E-02 | -1.1441E-02 | 4.2435E-03 | -1.0045E-03 | 1.5485E-04 | -1.4286E-05 | 5.8681E-07 |
| 11 | -1.4593 | -4.2774E-02 | 1.5011E-02 | -6.1897E-03 | 1.2963E-03 | -9.0532E-05 | -2.0454E-05 | 5.2791E-06 | -4.4627E-07 | 1.3296E-08 |
| 12 | -1.4838 | 7.7804E-03 | -8.9827E-03 | 1.7557E-03 | -1.4641E-04 | -8.203E-06 | 3.6874E-06 | -4.3428E-07 | 2.4087E-08 | -5.2483E-10 |
| 13 | -1.0995 | -1.1016E-01 | 2.8309E-02 | -6.2644E-03 | 1.2234E-03 | -1.8003E-04 | 1.8213E-05 | -1.1954E-06 | 4.5732E-08 | -7.6776E-10 |
| 14 | -1.0071 | -1.2453E-01 | 4.0103E-02 | -1.1142E-02 | 2.3196E-03 | -3.4118E-04 | 3.3336E-05 | -2.0168E-06 | 6.7662E-08 | -9.5736E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.13 | mm | 0.076 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.535 for 1.54 /
  55.74, 1.546 for 1.55 / 56.11, 1.567 for 1.57 / 37.32, 1.678 for 1.68 / 19.25 the focal length is
  5.128 mm and the rays meet; with the printed ones it is 5.062 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- A4 of surface 12 is printed as 7.7804E-02. The rays only meet with 7.7804E-03, and example 3 of
  the patent has 4.6E-03 there.
