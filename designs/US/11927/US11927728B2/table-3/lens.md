# Miniature camera lens, 10 elements, 7.2 mm, f/1.6

- lens: US11927728B2/table-3
- source: US11927728B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.2
- f_number: 1.6
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens group". It
has 10 elements and 20 aspheric surfaces. The focal length is 7.2 mm at f/1.6, with a half field of
39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6964 behind surface 1, as printed in the patent.
- F-number 1.6 (focal length divided by entrance pupil diameter).
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2814 | 0.8247 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.9751 | 0.1232 | air | asphere |
| 3 | 8.1230 | 0.32 | 1.67 / 20.4 | element 2, asphere |
| 4 | 18.5599 | 0.059 | air | asphere |
| 5 | 30.6517 | 0.32 | 1.67 / 20.4 | element 3, asphere |
| 6 | 6.5601 | 0.1782 | air | asphere |
| 7 | 3.7387 | 0.8997 | 1.55 / 56.1 | element 4, asphere |
| 8 | 11.8524 | 0.3576 | air | asphere |
| 9 | 8.3030 | 0.32 | 1.67 / 20.4 | element 5, asphere |
| 10 | 7.5376 | 0.4267 | air | asphere |
| 11 | -7.4516 | 0.4404 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.5410 | 0.05 | air | asphere |
| 13 | -33.5752 | 0.6101 | 1.68 / 19.2 | element 7, asphere |
| 14 | -67.1035 | 0.3569 | air | asphere |
| 15 | -65.7699 | 0.9557 | 1.67 / 20.4 | element 8, asphere |
| 16 | -20.4115 | 0.5566 | air | asphere |
| 17 | -6.9702 | 0.45 | 1.62 / 23.5 | element 9, asphere |
| 18 | -8.1708 | 0.283 | air | asphere |
| 19 | -3.8311 | 0.45 | 1.55 / 56.1 | element 10, asphere |
| 20 | 19.6354 | 0.2353 | air | asphere |
| 21 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 22 | infinity | 0.3812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.4069 | -6.0269E-04 | 2.1832E-04 | -7.2886E-04 | 4.1694E-04 | -1.6734E-04 | 3.7174E-05 | -4.6936E-06 | 3.4821E-07 | -1.2712E-08 |
| 2 | -54.074 | 1.1068E-02 | -1.3526E-02 | 1.2077E-02 | -8.2664E-03 | 3.6573E-03 | -1.0213E-03 | 1.7453E-04 | -1.6646E-05 | 6.7883E-07 |
| 3 | -98.4806 | -1.6459E-02 | 6.9363E-03 | 3.3872E-03 | -5.8733E-03 | 3.5826E-03 | -1.216E-03 | 2.3615E-04 | -2.443E-05 | 1.0451E-06 |
| 4 | 60.4555 | -1.7678E-02 | 3.1459E-02 | -3.5235E-02 | 2.4913E-02 | -1.0892E-02 | 2.9671E-03 | -4.9438E-04 | 4.6369E-05 | -1.8844E-06 |
| 5 | 99 | 2.2468E-02 | -3.2103E-03 | -2.2018E-02 | 2.4467E-02 | -1.3109E-02 | 4.141E-03 | -7.7656E-04 | 7.9783E-05 | -3.4668E-06 |
| 6 | -45.6925 | 2.664E-02 | -3.0885E-02 | 1.3791E-02 | -1.5779E-03 | -1.3825E-03 | 8.1832E-04 | -1.9792E-04 | 2.2865E-05 | -1.0372E-06 |
| 7 | -0.0455 | -1.1734E-02 | -1.4733E-05 | -3.2677E-03 | 4.6083E-03 | -2.9311E-03 | 1.1158E-03 | -2.5128E-04 | 3.0842E-05 | -1.6021E-06 |
| 8 | 29.4679 | -1.0988E-02 | -5.3844E-03 | 5.6865E-03 | -5.7164E-03 | 3.5602E-03 | -1.2866E-03 | 2.7167E-04 | -3.0827E-05 | 1.399E-06 |
| 9 | -17.4872 | -2.0373E-02 | -3.9626E-03 | 9.1487E-04 | -2.2755E-03 | 3.1824E-03 | -1.6128E-03 | 4.0464E-04 | -5.1621E-05 | 2.6602E-06 |
| 10 | -54.3821 | 4.3063E-03 | -1.1291E-02 | 9.1543E-03 | -8.7786E-03 | 6.4961E-03 | -2.7344E-03 | 6.4734E-04 | -8.1557E-05 | 4.2792E-06 |
| 11 | -9.1541 | 3.3082E-04 | 9.3223E-03 | 1.0224E-04 | -6.0518E-03 | 4.745E-03 | -1.7908E-03 | 3.6184E-04 | -3.6734E-05 | 1.414E-06 |
| 12 | -0.1162 | -3.8814E-03 | 2.3541E-02 | -1.3157E-02 | 7.3517E-04 | 2.9635E-03 | -1.5924E-03 | 3.7111E-04 | -4.1645E-05 | 1.8249E-06 |
| 13 | 81.1136 | -1.0275E-02 | 7.8423E-03 | -7.8201E-03 | 2.3484E-03 | 2.5243E-04 | -2.8661E-04 | 5.6991E-05 | -3.6042E-06 | -1.8856E-08 |
| 14 | 95.1569 | -7.1148E-03 | -1.0785E-02 | 7.7187E-03 | -4.5597E-03 | 1.8035E-03 | -4.2892E-04 | 5.796E-05 | -4.0208E-06 | 1.0845E-07 |
| 15 | -20.0652 | -8.238E-03 | -1.0134E-02 | 6.3787E-03 | -3.1411E-03 | 9.8031E-04 | -1.8E-04 | 1.7386E-05 | -6.4998E-07 | -2.4495E-09 |
| 16 | 30.0567 | 3.4006E-03 | -7.4776E-03 | 2.9064E-03 | -6.281E-04 | 8.1798E-05 | -7.3286E-06 | 5.1088E-07 | -2.4821E-08 | 5.5755E-10 |
| 17 | 1.1019 | 2.3478E-02 | -1.9779E-02 | 4.5279E-03 | -6.9843E-05 | -1.5144E-04 | 2.9614E-05 | -2.5709E-06 | 1.0978E-07 | -1.8765E-09 |
| 18 | 1.3737 | 3.1692E-02 | -1.8587E-02 | 4.7151E-03 | -6.6134E-04 | 5.1135E-05 | -1.7072E-06 | -2.7015E-08 | 3.6849E-09 | -7.6948E-11 |
| 19 | -1.9631 | 7.579E-03 | -6.2821E-04 | -2.7097E-04 | 8.0064E-05 | -9.1921E-06 | 5.6756E-07 | -1.9908E-08 | 3.7484E-10 | -2.9518E-12 |
| 20 | 11.5001 | -8.773E-03 | 1.4048E-03 | -1.6865E-04 | 9.8823E-06 | -1.6832E-07 | -8.2569E-09 | 4.3051E-10 | -6.4963E-12 | 2.2567E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.2 | mm | 0.123 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.678 for 1.68 / 19.2 the focal length is 7.197 mm and the rays meet; with the printed ones it is
  7.088 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- Rays in the inner 85 percent of the aperture meet within 7.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
