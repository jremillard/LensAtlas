# Miniature camera lens, 4 elements, 1.09 mm

- lens: US8896939B2/example-10
- source: US8896939B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.09
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 1.09 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints KA = 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.1761 | 1.3764 | 1.7725 / 49.6 | element 1 |
| 2 | 4.377 | 2.2372 | air |  |
| 3 | 7.5697 | 1.05 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 1.0232 | 0.8481 | air | asphere |
| 5 | 2.0185 | 2.2 | 1.65181 / 21 | element 3, asphere |
| 6 | 1000 | 0.22 | air | asphere |
| 7 | infinity | 0.3094 | air | stop |
| 8 | -1000 | 1.7047 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -1.1342 | 1.8 | air | asphere |
| 10 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.0964 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.1049770E-02 | -7.8779149E-03 | -3.3126003E-04 | 8.3024304E-05 | 3.2219390E-05 | 6.7152372E-06 | 5.3021057E-07 |
| 4 | -1 | 7.4032550E-02 | -3.2325454E-02 | 1.2710980E-02 | 9.8608357E-03 | 9.2729186E-04 | -1.2097047E-03 | -9.3037853E-04 |
| 5 | -1 | -2.4921375E-02 | 6.5979357E-02 | -1.5877328E-02 | -2.5286593E-04 | 3.6709338E-03 | 1.5011329E-03 | -2.2996127E-05 |
| 6 | -1 | 4.0337978E-02 | -5.4011336E-02 | 5.9186158E-02 | 1.0727260E-01 | -1.8515481E-03 | -1.0137488E-01 | -5.6986103E-02 |
| 8 | -1 | -3.8366826E-02 | -6.8175441E-02 | -2.6868762E-01 | 1.1783688E+00 | -9.3797061E-01 | -1.1776636E+00 | -1.3899522E-01 |
| 9 | -1 | -7.6410674E-02 | 9.3410259E-02 | -7.5123881E-02 | -1.4023581E-02 | 2.0502490E-02 | 9.2210629E-03 | -2.3027895E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.6707300E-07 | -9.6242708E-08 | -3.2695109E-08 | -7.0827766E-09 | -7.8723549E-10 | 3.1926222E-10 | 2.7850832E-10 |
| 4 | -4.9435722E-04 | -1.9540421E-04 | -2.9930404E-05 | 5.1252985E-05 | -6.1350390E-06 | -2.6281426E-06 | -6.7187873E-07 |
| 5 | -3.0145792E-04 | -1.6943331E-04 | -3.7640183E-05 | 5.5710989E-05 | 9.5788285E-07 | -1.6429810E-06 | -2.4802545E-06 |
| 6 | -5.8655217E-02 | -2.0917184E-02 | 1.6062322E-02 | 1.3200323E-01 | 1.4549135E-01 | 3.1627017E-02 | -6.9400047E-02 |
| 8 | 2.7508992E+00 | 2.6574860E+00 | -2.4187030E+00 | -4.4845308E+00 | -2.1773579E+00 | 1.4877129E+00 | 3.7827381E+00 |
| 9 | -4.8370712E-03 | -3.0917945E-03 | -6.5442043E-04 | 3.5812212E-04 | 5.5149146E-04 | 4.2539773E-04 | 2.0124978E-04 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.3678554E-10 | 4.2913953E-11 | 2.6549557E-12 | -7.4665950E-12 |
| 4 | 5.9129031E-08 | 2.6842531E-07 | 2.6392422E-07 | 2.1576211E-07 |
| 5 | -1.9447676E-06 | -1.2247259E-06 | -2.7154630E-07 | 4.2258858E-07 |
| 6 | 1.6921584E-01 | -2.1987059E-01 | -9.6024239E-01 | 8.8070586E-01 |
| 8 | 8.2390345E+00 | 2.4455762E-01 | -1.9020265E+01 | 1.0361449E+01 |
| 9 | 3.7908012E-05 | -2.5975570E-05 | -4.5639461E-05 | 1.1767671E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.09 | mm | 0.006 | printed | lens table of Example 10 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.98 | mm | 0.0638 | printed | lens table of Example 10 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.35 | mm | 0.0188 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Taken from US9036278B2, which prints the same example, where US8896939B2 has another digit: A4 of
  surface 5 is 6.5979357E-02 (here printed 6.5978357E-02). The other examples of both patents show
  that these are printing faults.
- Corrected on 2026-12-30: the thickness of surface 8 is 1.7047; LensAtlas had 1.704 before, because
  a digit was lost in reading. Text of the patent.
