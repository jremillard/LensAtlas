# Camera lens, 4 elements, 1.14 mm

- lens: US8896939B2/example-8
- source: US8896939B2
- example: Example 8, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.14
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements and 6 aspheric surfaces. The focal length is 1.14 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.397 | 1.3029 | 1.7725 / 49.6 | element 1 |
| 2 | 4.4731 | 2.341 | air |  |
| 3 | 7.9473 | 1.05 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 1.0911 | 0.6925 | air | asphere |
| 5 | 1.8627 | 2.2296 | 1.614 / 25.5 | element 3, asphere |
| 6 | 15.227 | 0.22 | air | asphere |
| 7 | infinity | 0.2665 | air | stop |
| 8 | -83.4063 | 1.75 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -1.0853 | 1.9 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.2163 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.1113285E-02 | -7.8243289E-03 | -3.1953969E-04 | 8.5750030E-05 | 3.2922672E-05 | 6.9102816E-06 | 5.8585316E-07 | -1.5125741E-07 | -9.1916502E-08 | -3.1565515E-08 | -6.8139626E-09 | -7.3284602E-10 | 3.2628197E-10 | 2.7752611E-10 | 1.3556617E-10 | 4.2263601E-11 | 2.8703329E-12 | -7.5778872E-12 |
| 4 | -1 | 7.3767833E-02 | -3.4003523E-02 | 1.2020392E-02 | 9.6117660E-03 | 8.4892814E-04 | -1.2256570E-03 | -9.2571911E-04 | -4.8483050E-04 | 1.8653430E-04 | -2.3147216E-05 | 5.5956590E-05 | -6.1350390E-06 | -2.6281426E-06 | -6.7187873E-07 | 5.9129031E-08 | 2.6842531E-07 | 2.6392422E-07 | 2.1576211E-07 |
| 5 | -1 | -2.5895496E-02 | 7.0436259E-02 | -1.4410001E-02 | 2.9088794E-04 | 3.8894779E-03 | 1.5867149E-03 | 4.4417977E-06 | -2.9927081E-04 | -1.7697892E-04 | -4.7630041E-05 | 4.6490053E-05 | 9.5788285E-07 | -1.6429810E-06 | -2.4802545E-06 | -1.9447676E-06 | -1.2247259E-06 | -2.7154630E-07 | 4.2258858E-07 |
| 6 | -1 | 3.2682146E-02 | -5.9939646E-02 | 5.7156137E-02 | 1.1000451E-01 | 6.1152205E-03 | -8.7500416E-02 | -5.6986103E-02 | -5.8655217E-02 | -2.0917184E-02 | 1.6062322E-02 | 1.3200323E-01 | 1.4549135E-01 | 3.1627017E-02 | -6.9400047E-02 | 1.6921584E-01 | -2.1987059E-01 | -9.6024239E-01 | 8.8070586E-01 |
| 8 | -1.0000004 | -3.8784081E-02 | -6.6193770E-02 | -2.6609879E-01 | 1.1806929E+00 | -9.3640408E-01 | -1.1771837E+00 | -1.3994775E-01 | 2.7508992E+00 | 2.6574860E+00 | -2.4187030E+00 | -4.4845308E+00 | -2.1773579E+00 | 1.4877129E+00 | 3.7827381E+00 | 8.2390345E+00 | 2.4455762E-01 | -1.9020265E+01 | 1.0361449E+01 |
| 9 | -1 | -7.5015455E-02 | 9.3342461E-02 | -7.4764506E-02 | -1.3819542E-02 | 2.0394970E-02 | 8.8642109E-03 | -2.8042210E-03 | -5.3962377E-03 | -3.6506444E-03 | -6.5442043E-04 | 3.5812212E-04 | 5.5149146E-04 | 4.2539773E-04 | 2.0124978E-04 | 3.7908012E-05 | -2.5975570E-05 | -4.5639461E-05 | 1.1767671E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.14 | mm | 0.006 | printed | lens table of Example 8 in text.md |
| f_element1 | focal length of element 1 in air |  | -8.15 | mm | 0.0652 | printed | lens table of Example 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.5 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
