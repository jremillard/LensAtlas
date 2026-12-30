# Miniature camera lens, 7 elements, 2.01 mm

- lens: US11940600B2/example-5
- source: US11940600B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.01
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly".
It has 7 elements and 14 aspheric surfaces. The focal length is 2.01 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.1463 | 0.3379 | 1.54 / 55.9 | element 1, asphere |
| 2 | 10.0418 | 0.2611 | air | asphere |
| 3 | 1.7214 | 0.3624 | 1.64 / 23.5 | element 2, asphere |
| 4 | 2.5396 | 0.2015 | air | asphere |
| 5 | infinity | 0.026 | air | stop in the patent, stop |
| 6 | 2.8664 | 0.687 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -2.1901 | 0.0831 | air | 6 in the patent, asphere |
| 8 | -9.885 | 0.24 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 3.4721 | 0.024 | air | 8 in the patent, asphere |
| 10 | 8.4208 | 0.2977 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -25 | 0.024 | air | 10 in the patent, asphere |
| 12 | 1046.212 | 0.6122 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -1.4034 | 0.2029 | air | 12 in the patent, asphere |
| 14 | 1.0331 | 0.4345 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 0.6594 | 0.5306 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.5212 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -29.0305 | 3.1626E-01 | -3.7188E-01 | 3.3537E-01 | -2.1851E-01 | 9.319E-02 | -2.3146E-02 | 2.5117E-03 |
| 2 | -8.5105 | 8.8226E-01 | -1.2743E+00 | 1.8833E+00 | -2.191E+00 | 1.3939E+00 | -6.1189E-01 | 2.1574E-01 |
| 3 | 1.7631 | 1.8156E-01 | -5.2039E-01 | 1.3045E+00 | -3.0845E+00 | 4.4818E+00 | -4.812E+00 | 2.9133E+00 |
| 4 | 5.3744 | 2.0253E-01 | -4.5635E-01 | 4.5862E+00 | -2.4602E+01 | 7.9314E+01 | -1.3931E+02 | 1.1259E+02 |
| 6 | 3.2914 | 7.4618E-02 | -7.0211E-01 | 1.0754E+01 | -1.0584E+02 | 6.1869E+02 | -2.2102E+03 | 4.6628E+03 |
| 7 | 4.2771 | -4.0823E-01 | 1.0354E-01 | 3.5011E+00 | -3.4432E+01 | 1.5448E+02 | -4.0293E+02 | 6.3384E+02 |
| 8 | 30.8068 | -8.7301E-01 | 1.9589E+00 | -8.9576E+00 | 3.6682E+01 | -1.2017E+02 | 2.7454E+02 | -3.7984E+02 |
| 9 | -50.7562 | -7.0709E-01 | 3.1898E+00 | -1.2893E+01 | 3.4687E+01 | -5.9117E+01 | 6.2107E+01 | -3.6501E+01 |
| 10 | -93.7464 | -3.4804E-01 | 2.9741E+00 | -1.4488E+01 | 4.2268E+01 | -7.7601E+01 | 9.0728E+01 | -6.5536E+01 |
| 11 | 99 | -1.1446E-02 | 9.2921E-01 | -5.7487E+00 | 1.7724E+01 | -3.2211E+01 | 3.5897E+01 | -2.4223E+01 |
| 12 | 99 | -4.6715E-02 | 5.582E-01 | -3.7376E+00 | 1.2612E+01 | -2.3782E+01 | 2.6602E+01 | -1.7616E+01 |
| 13 | -0.2129 | -3.7257E-01 | 1.7871E+00 | -4.782E+00 | 8.8995E+00 | -1.0798E+01 | 8.4156E+00 | -4.0272E+00 |
| 14 | -7.7649 | -3.8718E-01 | 4.5762E-01 | -5.8676E-01 | 5.8348E-01 | -4.1175E-01 | 1.7381E-01 | -3.4712E-02 |
| 15 | -3.2611 | -2.2741E-01 | 2.2745E-01 | -1.7318E-01 | 9.2626E-02 | -3.4219E-02 | 8.4998E-03 | -1.3485E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | -5.2985E+03 | 2.4682E+03 |
| 7 | -5.6011E+02 | 2.1227E+02 |
| 8 | 2.8248E+02 | -8.6179E+01 |
| 9 | 9.2533E+00 | -7.9157E-02 |
| 10 | 2.6699E+01 | -4.7107E+00 |
| 11 | 9.1477E+00 | -1.4958E+00 |
| 12 | 6.4058E+00 | -9.9136E-01 |
| 13 | 1.0651E+00 | -1.1805E-01 |
| 14 | 1.2524E-03 | 3.1313E-04 |
| 15 | 1.2291E-04 | -4.8815E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.01 | mm | 0.00804 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.26 | mm | 0.0261 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | 7.06 | mm | 0.0565 | printed | lens table of Example 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 2.39 | mm | 0.0191 | printed | lens table of Example 5 in text.md |
| f_element4 | focal length of element 4 in air |  | -3.83 | mm | 0.0306 | printed | lens table of Example 5 in text.md |
| f_element5 | focal length of element 5 in air |  | 11.57 | mm | 0.0926 | printed | lens table of Example 5 in text.md |
| f_element6 | focal length of element 6 in air |  | 2.57 | mm | 0.0206 | printed | lens table of Example 5 in text.md |
| f_element7 | focal length of element 7 in air |  | -5.72 | mm | 0.0458 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.99293),
  `f_element2` (calculated 7.11813), `f_element6` (calculated 2.54875). The patent means something
  else, or the number was misread.
