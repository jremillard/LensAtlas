# Miniature camera lens, 10 elements, 7.47 mm, f/1.8

- lens: US12000988B2/table-3
- source: US12000988B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.47
- f_number: 1.8
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.47 mm at f/1.8, with a half field of
38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5988 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2859 | 1 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.0881 | 0.1147 | air | asphere |
| 3 | 17.9836 | 0.28 | 1.67 / 20.4 | element 2, asphere |
| 4 | 17.9805 | 0.0466 | air | asphere |
| 5 | 31.6582 | 0.36 | 1.67 / 20.4 | element 3, asphere |
| 6 | 7.8764 | 0.0522 | air | asphere |
| 7 | 4.0503 | 0.7197 | 1.55 / 56.1 | element 4, asphere |
| 8 | 11.6107 | 0.2898 | air | asphere |
| 9 | 7.2179 | 0.36 | 1.67 / 20.4 | element 5, asphere |
| 10 | 6.5317 | 0.5758 | air | asphere |
| 11 | -6.5303 | 0.36 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.8429 | 0.04 | air | asphere |
| 13 | 460.7189 | 0.6743 | 1.68 / 19.2 | element 7, asphere |
| 14 | -21.2807 | 0.5946 | air | asphere |
| 15 | -18.4478 | 0.48 | 1.67 / 20.4 | element 8, asphere |
| 16 | -19.3113 | 0.4985 | air | asphere |
| 17 | -5.0809 | 0.56 | 1.62 / 23.5 | element 9, asphere |
| 18 | -7.9774 | 0.3122 | air | asphere |
| 19 | -4.8950 | 0.55 | 1.55 / 56.1 | element 10, asphere |
| 20 | 19.4822 | 0.2379 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3838 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.4815 | -1.1402E-03 | -5.1489E-04 | -3.8154E-04 | 4.0565E-04 | -2.8373E-04 | 1.0994E-04 | -2.4221E-05 | 2.8885E-06 | -1.4389E-07 |
| 2 | -99 | 8.1436E-03 | -2.5434E-02 | 3.1202E-02 | -2.4023E-02 | 1.1853E-02 | -3.6895E-03 | 6.9446E-04 | -7.1463E-05 | 3.0604E-06 |
| 3 | -99 | -2.1625E-03 | -3.338E-02 | 6.2129E-02 | -5.6455E-02 | 3.1073E-02 | -1.0741E-02 | 2.2661E-03 | -2.6556E-04 | 1.3217E-05 |
| 4 | 72.2401 | 1.3667E-02 | -7.3019E-02 | 1.3217E-01 | -1.3019E-01 | 7.8018E-02 | -2.9287E-02 | 6.7331E-03 | -8.6504E-04 | 4.7405E-05 |
| 5 | 99 | 3.1401E-02 | -6.9394E-02 | 9.9903E-02 | -9.3133E-02 | 5.54E-02 | -2.0769E-02 | 4.7724E-03 | -6.1369E-04 | 3.3671E-05 |
| 6 | -47.2225 | 2.673E-02 | -4.6583E-02 | 4.2035E-02 | -2.5998E-02 | 1.2035E-02 | -3.8991E-03 | 8.2554E-04 | -1.038E-04 | 5.8488E-06 |
| 7 | 0.9898 | -9.2111E-04 | -2.6816E-02 | 2.5163E-02 | -1.1353E-02 | 2.0684E-03 | 5.5959E-04 | -3.9434E-04 | 8.3592E-05 | -6.5378E-06 |
| 8 | 34.4286 | -1.7947E-02 | 3.5494E-04 | -3.4258E-03 | 3.5218E-03 | -2.0922E-03 | 8.55E-04 | -2.2529E-04 | 3.729E-05 | -3.1739E-06 |
| 9 | -18.0839 | -2.748E-02 | -1.3736E-03 | -4.5046E-03 | 6.9445E-03 | -3.7976E-03 | 1.3184E-03 | -3.0041E-04 | 3.9308E-05 | -2.3941E-06 |
| 10 | -49.4145 | 3.7569E-03 | -1.3465E-02 | 7.8879E-03 | -4.4665E-03 | 3.9473E-03 | -2.2473E-03 | 7.2991E-04 | -1.2643E-04 | 9.0223E-06 |
| 11 | -0.1545 | 5.9302E-03 | 1.0045E-02 | -1.2225E-03 | -9.116E-03 | 8.4495E-03 | -3.6058E-03 | 8.1661E-04 | -9.3028E-05 | 4.0231E-06 |
| 12 | 0.4756 | -9.164E-03 | 4.3003E-02 | -2.8557E-02 | 5.5779E-03 | 3.0571E-03 | -2.1629E-03 | 5.5968E-04 | -6.9048E-05 | 3.3694E-06 |
| 13 | -99 | -1.7345E-02 | 1.7449E-02 | -1.5023E-02 | 5.7195E-03 | -8.9405E-04 | -3.3608E-05 | 3.4545E-05 | -4.9532E-06 | 2.4014E-07 |
| 14 | 36.4106 | 5.8873E-04 | -1.8396E-02 | 1.4373E-02 | -8.0787E-03 | 2.9337E-03 | -6.7423E-04 | 9.5385E-05 | -7.5081E-06 | 2.4869E-07 |
| 15 | -44.3371 | 3.2097E-03 | -2.8815E-02 | 1.444E-02 | -4.2417E-03 | 5.9959E-04 | 1.0741E-05 | -1.5083E-05 | 1.8098E-06 | -7.1037E-08 |
| 16 | 32.3527 | 1.5946E-02 | -2.8072E-02 | 1.3533E-02 | -3.7252E-03 | 6.4635E-04 | -7.2101E-05 | 5.0683E-06 | -2.0632E-07 | 3.7292E-09 |
| 17 | 0.1872 | 2.1918E-02 | -1.8796E-02 | 6.3406E-03 | -8.9663E-04 | -2.5024E-05 | 2.3892E-05 | -2.9892E-06 | 1.6071E-07 | -3.3012E-09 |
| 18 | 1.1599 | 2.4124E-02 | -1.3996E-02 | 4.0405E-03 | -7.1808E-04 | 7.7192E-05 | -4.6598E-06 | 1.2608E-07 | 2.3849E-10 | -5.7285E-11 |
| 19 | -2.1423 | 1.5657E-02 | -7.0438E-03 | 1.6013E-03 | -2.0066E-04 | 1.5439E-05 | -7.5286E-07 | 2.2731E-08 | -3.8754E-10 | 2.8465E-12 |
| 20 | 11.5595 | -5.8406E-03 | 4.5495E-05 | 6.16E-05 | -5.9718E-06 | 8.3891E-08 | 1.8689E-08 | -1.2734E-09 | 3.3057E-11 | -3.1766E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.47 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 7.471 mm and the rays meet; with
  the printed ones it is 7.326 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 6.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
