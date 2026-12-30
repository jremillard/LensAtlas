# Miniature camera lens, 7 elements, 4.07 mm

- lens: US11953655B2/example-2
- source: US11953655B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.07
- f_number: not given
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.07 mm, with a half field of 40.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.51 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4747 | 0.7349 | 1.81 / 46.6 | element 1, asphere |
| 2 | -400 | 0.04 | air | asphere |
| 3 | 6.2646 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.8255 | 0.1854 | air | asphere |
| 5 | 4.8538 | 0.4412 | 1.55 / 56.1 | element 3, asphere |
| 6 | 26.4609 | 0.4428 | air | asphere |
| 7 | -14.5323 | 0.4502 | 1.55 / 56.1 | element 4, asphere |
| 8 | 53.579 | 0.0884 | air | asphere |
| 9 | 2.9193 | 0.25 | 1.67 / 20.4 | element 5, asphere |
| 10 | 2.7963 | 0.2246 | air | asphere |
| 11 | 5.9712 | 0.6506 | 1.55 / 56.1 | element 6, asphere |
| 12 | -1.7565 | 0.3137 | air | asphere |
| 13 | -3.7519 | 0.3229 | 1.54 / 55.8 | element 7, asphere |
| 14 | 2.1238 | 0.3797 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.2 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0705 | -3.6842E-03 | 5.7195E-03 | -1.0058E-02 | 8.4109E-03 | -2.7979E-03 | -7.0608E-04 | 8.8576E-04 |
| 2 | -100 | 1.4386E-01 | -2.9858E-01 | 4.9152E-01 | -5.7788E-01 | 4.6413E-01 | -2.4699E-01 | 8.2799E-02 |
| 3 | 6.6728 | 1.4913E-01 | -3.9826E-01 | 6.8042E-01 | -8.1614E-01 | 6.5586E-01 | -3.471E-01 | 1.1599E-01 |
| 4 | -0.938 | -2.778E-02 | -3.9463E-02 | 8.6884E-02 | -9.5429E-02 | 2.9712E-02 | 3.7668E-02 | -4.8154E-02 |
| 5 | 4.6682 | 1.4072E-02 | -3.0075E-02 | 1.5924E-01 | -3.089E-01 | 3.9319E-01 | -3.0668E-01 | 1.4144E-01 |
| 6 | -5.9891 | -1.0286E-03 | -2.5204E-02 | 1.4936E-01 | -3.8853E-01 | 6.8001E-01 | -7.363E-01 | 4.8239E-01 |
| 7 | -2.4324 | -2.3639E-02 | -1.1676E-01 | 2.7562E-01 | -6.0956E-01 | 9.1299E-01 | -9.0525E-01 | 5.6383E-01 |
| 8 | -100 | -1.0998E-01 | -1.0719E-01 | 5.1554E-01 | -1.0563E+00 | 1.1591E+00 | -7.5526E-01 | 2.9792E-01 |
| 9 | -65.9719 | 8.2029E-02 | -8.7173E-01 | 2.3182E+00 | -3.3841E+00 | 2.9386E+00 | -1.5613E+00 | 4.9999E-01 |
| 10 | -44.6037 | 4.6435E-02 | -4.7272E-01 | 8.991E-01 | -9.3241E-01 | 5.7642E-01 | -2.1677E-01 | 4.864E-02 |
| 11 | -100 | 9.3546E-02 | -1.7833E-01 | 9.8615E-02 | 1.1694E-02 | -4.8847E-02 | 2.8592E-02 | -8.1851E-03 |
| 12 | -6.74 | 8.9335E-02 | -5.4855E-02 | -7.0992E-02 | 1.1272E-01 | -6.7989E-02 | 2.2161E-02 | -4.0972E-03 |
| 13 | -28.4669 | -6.7194E-02 | -9.9279E-02 | 9.3971E-02 | -3.4321E-02 | 6.938E-03 | -8.3626E-04 | 5.907E-05 |
| 14 | -1.562 | -1.9585E-01 | 8.1356E-02 | -2.7681E-02 | 7.1258E-03 | -1.3366E-03 | 1.6489E-04 | -1.1878E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.6528E-04 | 2.6913E-05 |
| 2 | -1.5754E-02 | 1.2898E-03 |
| 3 | -2.2095E-02 | 1.8192E-03 |
| 4 | 2.1153E-02 | -3.3028E-03 |
| 5 | -3.5739E-02 | 3.9191E-03 |
| 6 | -1.7234E-01 | 2.5832E-02 |
| 7 | -1.9804E-01 | 2.9657E-02 |
| 8 | -6.6744E-02 | 6.5723E-03 |
| 9 | -8.8928E-02 | 6.761E-03 |
| 10 | -5.9987E-03 | 3.1358E-04 |
| 11 | 1.2154E-03 | -7.497E-05 |
| 12 | 4.0454E-04 | -1.6594E-05 |
| 13 | -2.1983E-06 | 3.1299E-08 |
| 14 | 4.2096E-07 | -4.7872E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.07 | mm | 0.0163 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.05 | mm | 0.0244 | printed | lens table of Example 2 in text.md |
| f_element7 | focal length of element 7 in air |  | -2.48 | mm | 0.0198 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.94 | mm | 0.0315 | printed | lens table of Example 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 10.8 | mm | 0.0864 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | -20.87 | mm | 0.167 | printed | lens table of Example 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -533.53 | mm | 4.27 | printed | lens table of Example 2 in text.md |
| f_element6 | focal length of element 6 in air |  | 2.56 | mm | 0.0205 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.05055). The
  patent means something else, or the number was misread.
