# Miniature camera lens, 6 elements, 3.37 mm, f/1.91

- lens: US12379574B2/table-10
- source: US12379574B2
- example: Table 7, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.37
- f_number: 1.91
- half_field_deg: 40.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.37 mm at f/1.91, with a
half field of 40.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: 0.2893 behind surface 1, as printed in the patent.
- F-number 1.91 (focal length divided by entrance pupil diameter).
- Half field: 40.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1662 | 0.5637 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.7984 | 0.0984 | air | asphere |
| 3 | -20.9258 | 0.2 | 1.68 / 19.2 | element 2, asphere |
| 4 | 7.9112 | 0.217 | air | asphere |
| 5 | 13.3965 | 0.2562 | 1.62 / 25.8 | element 3, asphere |
| 6 | 15.2071 | 0.2133 | air | asphere |
| 7 | 8.4185 | 0.2033 | 1.68 / 19.2 | element 4, asphere |
| 8 | 3.8597 | 0.2327 | air | asphere |
| 9 | 1.7922 | 0.3881 | 1.54 / 55.7 | element 5, asphere |
| 10 | 80.0000 | 0.4623 | air | asphere |
| 11 | -6.2281 | 0.33 | 1.54 / 55.7 | element 6, asphere |
| 12 | 2.0573 | 0.0886 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.479 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1938 | -3.6267E-02 | -1.1372E-02 | -5.2222E-03 | -1.5879E-03 | -6.2361E-04 | -6.0354E-05 | -5.6431E-05 | 2.6374E-05 | -2.2678E-05 | 2.0929E-06 | -2.5362E-05 | -3.5413E-06 | -4.6548E-06 | 1.2613E-05 |
| 2 | -30.2255 | -3.2799E-02 | -5.6882E-03 | -5.901E-04 | -1.1458E-04 | -4.6084E-06 | -3.2488E-05 | -2.541E-05 | -2.0337E-05 | -4.0452E-06 | 2.1219E-06 | -5.1894E-07 | -1.3036E-06 | 2.3415E-06 | 6.7277E-06 |
| 3 | -61.2995 | 2.5584E-02 | 1.1641E-02 | 9.4653E-04 | 5.9607E-04 | 9.785E-05 | 2.3344E-06 | -2.2896E-05 | -1.8429E-05 | -2.637E-06 | 7.747E-06 | 4.9406E-07 | 1.8126E-06 | 6.0541E-06 | 4.0076E-06 |
| 4 | 49.7904 | 4.02E-02 | 9.8905E-03 | 1.1095E-03 | 5.9708E-04 | 1.2273E-04 | 6.7181E-05 | -4.3892E-07 | 1.4902E-05 | -1.1114E-06 | 1.1162E-05 | -1.2315E-07 | 1.402E-06 | -4.9712E-06 | -9.8563E-07 |
| 5 | 69.4175 | -9.1119E-02 | -2.0667E-03 | 5.6396E-04 | 7.1223E-04 | 1.257E-04 | 1.0563E-04 | 4.6093E-08 | 1.7833E-05 | 1.5865E-06 | 8.5385E-06 | 1.1631E-06 | 6.8647E-07 | 1.1913E-06 | -7.147E-07 |
| 6 | -8.0076 | -1.3802E-01 | 5.3967E-03 | 3.5357E-03 | 1.7667E-03 | -4.7495E-05 | 8.3691E-05 | -6.9088E-05 | 1.5467E-05 | -2.4146E-05 | 1.0828E-05 | -4.4097E-06 | 7.3855E-06 | -1.3378E-06 | -1.7801E-06 |
| 7 | -3.9911 | -2.7616E-01 | 5.591E-02 | -9.2339E-03 | -1.0193E-03 | -1.8563E-03 | 6.967E-04 | 1.3837E-05 | -5.1804E-05 | 1.4351E-04 | 9.9708E-05 | 7.8358E-05 | 3.9128E-05 | 3.687E-05 | 8.8276E-07 |
| 8 | -34.736 | -3.8259E-01 | 1.1237E-01 | -3.8812E-02 | 2.9904E-03 | -3.6577E-04 | 1.2472E-03 | -5.7045E-04 | 2.6411E-04 | 4.1803E-04 | 1.2937E-04 | 1.3009E-04 | 8.8804E-05 | 6.16E-05 | -1.7065E-05 |
| 9 | -8.887 | -6.6139E-01 | 7.8196E-02 | 4.5718E-02 | -1.5011E-04 | -8.4848E-03 | -8.6038E-04 | -1.0659E-04 | 4.3578E-04 | 7.4693E-04 | -1.3894E-04 | -4.3523E-04 | -9.8643E-05 | 2.1386E-04 | 9.4061E-05 |
| 10 | -99 | -1.3548E-01 | -5.8643E-02 | 2.256E-02 | -6.1516E-04 | 4.2333E-04 | 3.2983E-03 | -2.4423E-04 | -6.4826E-04 | 1.4674E-04 | -6.4533E-05 | -1.7897E-05 | -1.2711E-05 | 2.1145E-05 | 6.5706E-07 |
| 11 | -1.0947 | -2.7075E-01 | 3.2549E-01 | -1.6513E-01 | 8.6714E-02 | -3.8316E-02 | 1.2371E-02 | -4.1221E-03 | 1.4244E-03 | -4.4421E-04 | -9.4902E-06 | 8.2457E-06 | 5.0294E-05 | -5.4473E-05 | 3.0138E-06 |
| 12 | -25.3427 | -1.2616E+00 | 3.1761E-01 | -3.1851E-02 | 3.3718E-02 | -2.2435E-02 | 5.7009E-03 | -1.7514E-03 | 8.039E-04 | 2.002E-05 | -3.6009E-04 | 2.9539E-04 | 5.8008E-04 | 5.8072E-04 | 2.8759E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0511 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.678 for 1.68 / 19.2 the focal length is 3.376 mm and the rays meet; with
  the printed ones it is 3.326 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The aspheric terms fall off so slowly with the power that they seem to be meant for a height
  divided by a normalization radius, or for another form of polynomial. The patent does not tell a
  radius. With the terms as printed the rays near the axis meet, but not those of the field.
