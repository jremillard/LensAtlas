# Miniature camera lens, 5 elements, 5.06 mm

- lens: US11493734B2/table-8
- source: US11493734B2
- example: Table 8, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly
including five lenses of +−++− or +−−+− refractive powers". It has 5 elements and 10 aspheric
surfaces. The focal length is 5.06 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2388 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3683 | 0.6897 | 1.55 / 56.1 | element 1, asphere |
| 2 | 8.1162 | 0.2438 | air | asphere |
| 3 | 34.5279 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.0172 | 0.4076 | air | asphere |
| 5 | 18.2654 | 0.22 | 1.55 / 56.1 | element 3, asphere |
| 6 | 18.291 | 0.7848 | air | asphere |
| 7 | 12.497 | 0.6524 | 1.67 / 20.4 | element 4, asphere |
| 8 | -9.4884 | 0.4207 | air | asphere |
| 9 | -2.607 | 0.32 | 1.54 / 55.9 | element 5, asphere |
| 10 | 10.6938 | 0.8611 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.3375 | -1.5314E-02 | -5.7572E-03 | -9.896E-02 | 6.2379E-01 | -2.0139E+00 | 3.6645E+00 | -3.8503E+00 |
| 2 | -23.2632 | -1.434E-02 | 1.7818E-01 | -1.2312E+00 | 5.8997E+00 | -1.7372E+01 | 3.1339E+01 | -3.3318E+01 |
| 3 | -95 | -1.5584E-02 | -1.8745E-01 | 3.7079E+00 | -2.3755E+01 | 9.0916E+01 | -2.1897E+02 | 3.2372E+02 |
| 4 | -0.1176 | -2.8129E-02 | 1.0437E+00 | -1.0677E+01 | 8.2882E+01 | -4.0385E+02 | 1.2327E+03 | -2.2885E+03 |
| 5 | -66.528 | -1.9182E-01 | -7.0279E-02 | 1.006E+00 | -3.011E+00 | 6.1451E+00 | -8.3038E+00 | 7.0357E+00 |
| 6 | -37.9486 | -1.8511E-01 | 1.0365E-01 | -6.2049E-02 | 3.5503E-01 | -6.3808E-01 | 6.1038E-01 | -3.4438E-01 |
| 7 | 55.8938 | -1.2444E-02 | -8.1561E-02 | -8.5431E-02 | 3.361E-01 | -4.5425E-01 | 3.2752E-01 | -1.3068E-01 |
| 8 | 5.7725 | 1.6934E-01 | -4.327E-01 | 5.1794E-01 | -4.5014E-01 | 2.8292E-01 | -1.2338E-01 | 3.4718E-02 |
| 9 | -0.1996 | 3.0356E-01 | -9.628E-01 | 1.0994E+00 | -6.6704E-01 | 2.4309E-01 | -5.5201E-02 | 7.6901E-03 |
| 10 | -10.6939 | 6.0997E-02 | -4.2124E-01 | 4.2446E-01 | -2.1383E-01 | 6.435E-02 | -1.2171E-02 | 1.426E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2.1767E+00 | -5.1301E-01 |
| 2 | 1.8806E+01 | -4.2025E+00 |
| 3 | -2.6846E+02 | 9.5676E+01 |
| 4 | 2.3612E+03 | -1.0377E+03 |
| 5 | -3.4232E+00 | 7.3969E-01 |
| 6 | 9.3411E-02 | -5.4322E-03 |
| 7 | 2.7032E-02 | -2.251E-03 |
| 8 | -5.5828E-03 | 3.8591E-04 |
| 9 | -6.0438E-04 | 2.0595E-05 |
| 10 | -9.4739E-05 | 2.7252E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.099 | printed | lens table of Table 8 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | lens table of Table 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.98 | mm | 0.0398 | printed | lens table of Table 8 in text.md |
| f_element3 | focal length of element 3 in air |  | 5924.8 | mm | 47.4 | printed | lens table of Table 8 in text.md |
| f_element4 | focal length of element 4 in air |  | 8.2 | mm | 0.0656 | printed | lens table of Table 8 in text.md |
| f_element5 | focal length of element 5 in air |  | -3.87 | mm | 0.031 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  5859.68). The patent means something else, or the number was misread.
- Focal length: the table gives 4.989 mm and the patent prints 5.06. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
