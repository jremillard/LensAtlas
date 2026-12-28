# Camera lens, 16 elements, 18.5 mm, f/3.61

- lens: US9477070B2/example-1
- source: US9477070B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 3.61
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 8 aspheric surfaces. The focal length is 18.5 mm at f/3.61, with a half field of 40.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.12193 | 1.61 | 1.92286 / 20.88 | element 1 |
| 2 | 61.95 | 5.4 | 1.59282 / 68.63 | element 2 |
| 3 | infinity | 0.1 | air |  |
| 4 | 50.33009 | 4 | 1.755 / 52.32 | element 3 |
| 5 | 160.32074 | 0.698 | air |  |
| 6 | 870.65893 | 1.25 | 1.85135 / 40.23 | element 4, asphere |
| 7 | 16.61875 | 5.892 | air | asphere |
| 8 | -47.83544 | 0.85 | 1.83481 / 42.73 | element 5 |
| 9 | 36.22386 | 0.44 | air |  |
| 10 | 28.76033 | 4.58 | 1.92286 / 20.88 | element 6 |
| 11 | -49.28002 | 3.091 | air |  |
| 12 | -36.68885 | 1 | 1.79839 / 45.28 | element 7, asphere |
| 13 | 199.99995 | 20.999 | air | asphere |
| 14 | 17.31958 | 4 | 1.56867 / 58.5 | element 8, asphere |
| 15 | -1504.88688 | 1.3 | air | asphere |
| 16 | infinity | 2.8 | air | stop |
| 17 | 25.706 | 4.1 | 1.497 / 81.54 | element 9 |
| 18 | -25.706 | 0.7 | 1.92286 / 20.88 | element 10 |
| 19 | -186.46145 | 2 | air |  |
| 20 | -46.12744 | 2.11 | 2.00069 / 25.46 | element 11 |
| 21 | -19.965 | 1 | 1.673 / 38.15 | element 12 |
| 22 | 38.85149 | 4 | air |  |
| 23 | 24.81745 | 5 | 1.6663 / 55.16 | element 13, asphere |
| 24 | -31.50917 | 4 | air | asphere |
| 25 | -24.21079 | 1.51 | 1.883 / 40.76 | element 14 |
| 26 | 50.397 | 2.99 | 1.72825 / 28.46 | element 15 |
| 27 | -96.38585 | 2 | air |  |
| 28 | -99.96628 | 2.57 | 1.48749 / 70.23 | element 16 |
| 29 | -48.81415 | 2 | air |  |
| 30 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 31 | infinity | 16.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -3.3258659E-05 | 1.0879994E-04 | -4.7885502E-06 | -1.0759633E-06 | 6.1277394E-08 | 4.4147811E-09 | -3.4318863E-11 |
| 7 | 0 | -1.3257457E-06 | 1.0274592E-04 | -3.8403367E-06 | 4.2461037E-09 | -1.0911228E-07 | 3.6932216E-09 | 9.9033512E-10 |
| 12 | 0 | -2.5716568E-04 | -3.1477418E-05 | -5.8230201E-07 | 1.3471177E-06 | -6.6131579E-08 | -1.1914342E-09 | -2.4884705E-09 |
| 13 | 0 | -2.4949403E-04 | -3.5725409E-05 | 2.1839917E-06 | 4.3156603E-07 | 4.689015E-08 | -2.7142956E-09 | -1.3765897E-09 |
| 14 | 0 | -2.5260169E-05 | 7.5611598E-06 | -8.867925E-06 | 1.3986681E-06 | -3.8239999E-08 | -6.2990664E-09 | -1.6339604E-11 |
| 15 | 0 | -3.2153387E-05 | 3.5024607E-05 | -1.4415764E-05 | 2.0048636E-06 | 8.5395147E-08 | -2.7593537E-08 | -1.5824477E-09 |
| 23 | 0 | -3.5430903E-05 | -3.0748443E-06 | -7.949826E-06 | 5.3530373E-07 | 9.9676262E-08 | -6.5293589E-09 | -1.1113069E-09 |
| 24 | 0 | -3.8587863E-05 | 3.4605942E-05 | -2.2352878E-06 | -1.5966209E-07 | 2.711544E-08 | 3.996505E-09 | -1.1028928E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -1.6729044E-11 | -9.9458644E-13 | 3.6090358E-15 | 2.0883127E-15 | 2.1746094E-16 | 1.1722253E-17 | 1.5033988E-19 |
| 7 | -1.4923235E-11 | 7.5628602E-12 | -1.1009805E-12 | -4.1239435E-14 | 2.3398595E-15 | 4.1733591E-16 | 2.2479475E-17 |
| 12 | 2.7859801E-10 | 9.3821157E-12 | 4.7688895E-13 | -3.7218163E-14 | -1.5438437E-14 | -2.1576117E-15 | -2.3652804E-16 |
| 13 | -1.1766821E-10 | 9.5832042E-12 | 2.4935568E-12 | 2.8498926E-13 | 8.7246413E-15 | 6.5806925E-16 | -2.7329827E-16 |
| 14 | 3.5819503E-11 | -8.8035859E-12 | -5.7183112E-13 | 8.6147165E-14 | 3.2149749E-14 | 3.9749647E-15 | -1.533712E-17 |
| 15 | 9.7508883E-11 | 2.7671017E-11 | 3.2754768E-12 | 4.6387406E-14 | -3.6779862E-14 | -6.2819774E-15 | -5.7196441E-16 |
| 23 | -2.8251173E-10 | 1.2613768E-11 | 4.561189E-12 | 4.4996069E-13 | 1.7771658E-15 | -4.9618221E-15 | -8.9926075E-16 |
| 24 | 1.3092306E-10 | -4.5416954E-12 | -1.9602695E-12 | -1.185521E-13 | 1.2366695E-14 | 3.9780095E-15 | 2.7200359E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -4.0529382E-20 | -4.5240895E-21 | -1.9098322E-22 | 2.1242397E-23 |
| 7 | -8.7519908E-19 | -3.273636E-19 | -3.0000033E-20 | 3.6292592E-21 |
| 12 | -2.0527067E-17 | 6.8754879E-18 | 1.2534597E-18 | -1.3017061E-19 |
| 13 | -1.7352286E-16 | -6.9614104E-17 | 1.7448607E-17 | -9.1035356E-19 |
| 14 | -1.4810442E-16 | -3.1323886E-17 | 7.9878135E-18 | -4.0881988E-19 |
| 15 | -2.6177942E-17 | 9.2927985E-18 | 4.4727344E-18 | -4.2439516E-19 |
| 23 | -2.2844918E-16 | -3.1031128E-17 | 1.6555816E-17 | -1.0768819E-18 |
| 24 | -1.6159957E-17 | -1.8700513E-18 | -1.5981389E-18 | 1.4631615E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
