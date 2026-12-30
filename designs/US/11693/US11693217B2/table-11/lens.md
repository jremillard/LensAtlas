# Wide-angle lens, 5 elements, 2.04 mm, f/2.49

- lens: US11693217B2/table-11
- source: US11693217B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.04
- f_number: 2.49
- half_field_deg: 52.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.04 mm at f/2.49, with a
half field of 52.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 370 from surface 1.
- Stop: 0.0268 in front of surface 1.
- F-number 2.49 (focal length divided by entrance pupil diameter).
- Half field: 52.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -171.6969 | 0.4185 | 1.55 / 55.8 | element 1, asphere |
| 2 | -1.7409 | 0.1636 | air | asphere |
| 3 | 1.4568 | 0.2371 | 1.68 / 19.2 | element 2, asphere |
| 4 | 1.1813 | 0.2085 | air | asphere |
| 5 | -3.2390 | 0.6874 | 1.55 / 55.8 | element 3, asphere |
| 6 | -0.9069 | 0.1109 | air | asphere |
| 7 | -1.2787 | 0.15 | 1.67 / 20.4 | element 4, asphere |
| 8 | -1.1511 | 0.2886 | air | asphere |
| 9 | -2.0553 | 0.7826 | 1.54 / 55.8 | element 5, asphere |
| 10 | -10.0000 | 0.35 | air | asphere |
| 11 | infinity | 0.1878 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 99 | -1.5606E-02 | -6.5877E-04 | -3.5035E-06 | -1.3004E-05 | 1.9728E-06 | -5.4221E-06 | -3.5314E-06 | -6.5625E-06 | -2.8641E-06 |
| 2 | 2.7251 | -5.2413E-02 | 4.0426E-03 | -6.9542E-04 | 8.9541E-05 | -2.0332E-05 | 2.9164E-06 | 3.2463E-06 | 3.0592E-07 | 3.3179E-06 |
| 3 | -20.6995 | -8.5198E-02 | 1.9755E-02 | -1.5358E-03 | -9.6166E-04 | 3.8158E-04 | -2.094E-05 | 1.275E-05 | -1.7577E-05 | -1.1905E-06 |
| 4 | -7.0911 | -3.9399E-02 | 1.1424E-02 | -2.926E-03 | -1.1573E-03 | -1.9205E-04 | -3.2804E-04 | -3.9457E-05 | -3.3316E-05 | -5.6867E-06 |
| 5 | -29.6146 | 6.406E-02 | 2.0232E-02 | -2.8745E-03 | 9.4534E-05 | 2.2394E-04 | -2.9485E-04 | -1.6102E-04 | 5.6484E-05 | 1.2766E-05 |
| 6 | -0.4155 | 8.9895E-02 | 1.1286E-01 | -1.5321E-02 | 6.057E-03 | -1.1752E-03 | 2.9386E-03 | -6.8145E-05 | -4.9013E-05 | -1.6407E-04 |
| 7 | 0.4944 | -6.7541E-02 | 1.2792E-01 | -1.8121E-02 | 2.6906E-03 | -1.6158E-03 | 1.7088E-03 | -4.0479E-04 | 4.2914E-05 | 3.1859E-05 |
| 8 | -0.4969 | 6.9729E-01 | -3.0275E+00 | 5.121E+00 | -4.7467E+00 | 4.4424E+00 | -5.0465E+00 | 4.0392E+00 | -1.6908E+00 | 2.8018E-01 |
| 9 | -55.3559 | -3.9446E-01 | 4.0882E-02 | -2.2417E-02 | -1.0842E-01 | 5.5223E-02 | -2.5091E-02 | 1.771E-02 | -1.0737E-02 | 1.5127E-02 |
| 10 | 11.29 | -1.7776E-01 | -4.1042E-01 | 9.2789E-02 | -9.1903E-02 | 6.4504E-02 | -2.5746E-02 | 9.6977E-03 | -9.0833E-03 | 3.6216E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.04 | mm | 0.0182 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 55.8, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 2.041 mm
  and the rays meet; with the printed ones it is 2.027 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 2.5 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Field: the patent also prints the image height 2.43 mm.
