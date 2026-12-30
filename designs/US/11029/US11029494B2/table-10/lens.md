# Miniature camera lens, 5 elements, 4.01 mm, f/1.83

- lens: US11029494B2/table-10
- source: US11029494B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 1.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.01 mm at f/1.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4268 behind surface 1, as printed in the patent.
- F-number 1.83 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4335 | 0.7452 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.3879 | 0.0231 | air | asphere |
| 3 | 3.7257 | 0.246 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.2335 | 0.4609 | air | asphere |
| 5 | -13.0589 | 0.3994 | 1.55 / 56.1 | element 3, asphere |
| 6 | -92.9796 | 0.3001 | air | asphere |
| 7 | infinity | 0.543 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.4620 | 0.4664 | air | asphere |
| 9 | -0.8658 | 0.4 | 1.54 / 55.9 | element 5, asphere |
| 10 | -3.2459 | 0.3618 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3432 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3922 | -1.0332E-02 | 2.039E-01 | -1.0644E+00 | 3.2667E+00 | -6.2049E+00 | 7.3235E+00 | -5.2554E+00 | 2.083E+00 | -3.483E-01 |
| 2 | -90.1268 | -2.0111E-01 | -6.4361E-01 | 5.8215E+00 | -1.8436E+01 | 3.3392E+01 | -3.7639E+01 | 2.612E+01 | -1.0221E+01 | 1.725E+00 |
| 3 | -48.6402 | -2.7786E-01 | -8.9037E-02 | 4.837E+00 | -1.8361E+01 | 3.7555E+01 | -4.7172E+01 | 3.6375E+01 | -1.577E+01 | 2.9395E+00 |
| 4 | 10.9117 | -3.3076E-02 | 4.575E-02 | 6.0714E-01 | 1.6881E-01 | -1.0903E+01 | 3.6217E+01 | -5.4427E+01 | 4.0193E+01 | -1.1727E+01 |
| 5 | -99 | -2.1778E-01 | 3.8704E-01 | -1.0502E+00 | -7.0188E-01 | 1.2731E+01 | -3.7769E+01 | 5.4733E+01 | -4.0424E+01 | 1.2203E+01 |
| 6 | 99 | -1.7043E-01 | 8.3952E-02 | -3.2693E-01 | 9.3641E-01 | -1.9251E+00 | 2.4933E+00 | -1.9413E+00 | 8.3431E-01 | -1.4939E-01 |
| 7 | 99 | -1.317E-01 | 2.1472E-01 | -5.2702E-01 | 6.0964E-01 | -3.6815E-01 | 4.1541E-02 | 8.1902E-02 | -4.2982E-02 | 6.4761E-03 |
| 8 | -1.318 | 3.2475E-02 | -9.0158E-02 | 2.7947E-01 | -4.9636E-01 | 4.7953E-01 | -2.5881E-01 | 7.8809E-02 | -1.2714E-02 | 8.4692E-04 |
| 9 | -3.7632 | -3.224E-02 | -5.5232E-02 | 8.3509E-02 | -4.1658E-02 | 1.0838E-02 | -1.5624E-03 | 1.1085E-04 | -1.5586E-06 | -1.5803E-07 |
| 10 | -99 | 6.4471E-02 | -1.0747E-01 | 7.5997E-02 | -3.3902E-02 | 9.8772E-03 | -1.8949E-03 | 2.3223E-04 | -1.6484E-05 | 5.152E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.0861 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 4.004 mm and the rays meet; with
  the printed ones it is 3.933 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
