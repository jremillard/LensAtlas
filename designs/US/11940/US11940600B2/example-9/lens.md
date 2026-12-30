# Wide-angle lens, 7 elements, 2.14 mm

- lens: US11940600B2/example-9
- source: US11940600B2
- example: Example 9, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: not given
- half_field_deg: 62.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly". It has
7 elements and 14 aspheric surfaces. The focal length is 2.14 mm, with a half field of 62.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1672 behind surface 4, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 62.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.3263 | 0.287 | 1.54 / 55.9 | element 1, asphere |
| 2 | 5.6295 | 0.2448 | air | asphere |
| 3 | 1.6155 | 0.4026 | 1.64 / 23.5 | element 2, asphere |
| 4 | 2.9594 | 0.2118 | air | asphere |
| 5 | 3.3632 | 0.548 | 1.55 / 56.1 | element 3, asphere |
| 6 | -2.4098 | 0.024 | air | asphere |
| 7 | -30.1459 | 0.24 | 1.67 / 20.4 | element 4, asphere |
| 8 | 3.7137 | 0.024 | air | asphere |
| 9 | 12.7928 | 0.3253 | 1.55 / 56.1 | element 5, asphere |
| 10 | -5.4871 | 0.0243 | air | asphere |
| 11 | -8.6444 | 0.612 | 1.55 / 56.1 | element 6, asphere |
| 12 | -1.2361 | 0.3515 | air | asphere |
| 13 | -100 | 0.9903 | 1.54 / 55.9 | element 7, asphere |
| 14 | 1.5006 | 0.3422 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.2772 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -38.8639 | 3.7566E-01 | -5.1259E-01 | 5.1041E-01 | -3.485E-01 | 1.5123E-01 | -3.7711E-02 | 4.0573E-03 | 0 | 0 |
| 2 | 12.316 | 9.4719E-01 | -1.3917E+00 | 1.7358E+00 | -1.4289E+00 | 1.2785E+00 | -1.8386E+00 | 1.0055E+00 | 0 | 0 |
| 3 | 1.7585 | 1.456E-01 | -5.4633E-01 | 1.5843E+00 | -3.4965E+00 | 5.2278E+00 | -5.7144E+00 | 3.1538E+00 | 0 | 0 |
| 4 | 5.324 | 1.4656E-01 | 9.2541E-02 | -7.6464E-01 | 7.7389E+00 | -2.5555E+01 | 3.2896E+01 | 8.7561E+00 | 0 | 0 |
| 5 | 6.2493 | 9.0616E-02 | -8.1723E-01 | 1.0218E+01 | -8.3966E+01 | 4.2379E+02 | -1.3377E+03 | 2.5501E+03 | -2.6723E+03 | 1.1846E+03 |
| 6 | 4.9811 | -8.1806E-01 | 5.5946E+00 | -4.0001E+01 | 1.7054E+02 | -4.6422E+02 | 8.2003E+02 | -8.9585E+02 | 5.3268E+02 | -1.2126E+02 |
| 7 | 99 | -1.1778E+00 | 7.4186E+00 | -5.1107E+01 | 2.2362E+02 | -6.6285E+02 | 1.3406E+03 | -1.7442E+03 | 1.3074E+03 | -4.2876E+02 |
| 8 | -22.7848 | -6.9389E-01 | 3.7817E+00 | -1.6982E+01 | 5.0399E+01 | -9.8473E+01 | 1.256E+02 | -9.956E+01 | 4.4268E+01 | -8.4374E+00 |
| 9 | 36.7826 | -2.9189E-01 | 2.4282E+00 | -1.3293E+01 | 4.6351E+01 | -1.0364E+02 | 1.4834E+02 | -1.3143E+02 | 6.5678E+01 | -1.4167E+01 |
| 10 | -14.1355 | 1.3651E-01 | -3.5052E-01 | 4.2908E-01 | -5.0862E-01 | 1.9127E+00 | -5.3435E+00 | 7.476E+00 | -5.1066E+00 | 1.3705E+00 |
| 11 | 19.4261 | -7.8864E-02 | 2.0249E-01 | -3.7816E-01 | 1.0065E+00 | -1.6307E+00 | 5.0673E-01 | 1.7209E+00 | -2.0177E+00 | 6.6549E-01 |
| 12 | -0.2655 | -1.2145E-01 | 4.5992E-01 | -8.9019E-01 | 1.5335E+00 | -1.4748E+00 | 6.1611E-01 | 1.1058E-01 | -2.0339E-01 | 5.5047E-02 |
| 13 | -99 | -3.4034E-01 | 4.3918E-01 | -7.1412E-01 | 9.5117E-01 | -9.7617E-01 | 7.0903E-01 | -3.4707E-01 | 1.0269E-01 | -1.3457E-02 |
| 14 | -3.011 | -1.4409E-01 | 1.1205E-01 | -6.6659E-02 | 2.8179E-02 | -8.1665E-03 | 1.5647E-03 | -1.8814E-04 | 1.2802E-05 | -3.7555E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | lens table of Example 9 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.03 | mm | 0.0242 | printed | lens table of Example 9 in text.md |
| f_element2 | focal length of element 2 in air |  | 4.94 | mm | 0.0395 | printed | lens table of Example 9 in text.md |
| f_element3 | focal length of element 3 in air |  | 2.66 | mm | 0.0213 | printed | lens table of Example 9 in text.md |
| f_element4 | focal length of element 4 in air |  | -4.95 | mm | 0.0396 | printed | lens table of Example 9 in text.md |
| f_element5 | focal length of element 5 in air |  | 7.08 | mm | 0.0566 | printed | lens table of Example 9 in text.md |
| f_element6 | focal length of element 6 in air |  | 2.57 | mm | 0.0206 | printed | lens table of Example 9 in text.md |
| f_element7 | focal length of element 7 in air |  | -2.74 | mm | 0.0219 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element6` (calculated
  2.54777). The patent means something else, or the number was misread.
- Space behind surface 4: the patent prints 0.1672 up to the stop and 0.0446 from there, together
  0.2118. The file had only the first number.
- Surface 5 (printed as "55") had no aspheric terms in the file, and K of surface 4 was missing.
- **Doubtful values:** `f` (calculated 2.127). The other examples of the patent are also about 0.6
  to 1 % off.
