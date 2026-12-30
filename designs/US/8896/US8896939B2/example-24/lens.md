# Miniature camera lens, 4 elements, 1.14 mm

- lens: US8896939B2/example-24
- source: US8896939B2
- example: Example 24, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.14
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 1.14 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.11 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.1932 | 1.3804 | 1.7725 / 49.6 | element 1 |
| 2 | 4.4649 | 2.3447 | air | asphere |
| 3 | 8.5974 | 1.05 | 1.53391 / 55.9 | element 2, asphere |
| 4 | 1.0674 | 0.7205 | air | asphere |
| 5 | 1.8899 | 2.2 | 1.6336 / 23.6 | element 3, asphere |
| 6 | infinity | 0.22 | air | asphere |
| 7 | infinity | 0.2906 | air | stop, asphere |
| 8 | infinity | 1.7538 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -1.1165 | 1.5 | air | asphere |
| 10 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.3383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 | 8E+00 | -9.3739945E-01 | -1.1779172E+00 |
| 3 | 0 | 1.0840884E-02 | -7.8635056E-03 | -3.2665411E-04 | 8.430477E-05 | 3.261377E-05 | 6.8435065E-06 | 5.7179258E-07 |
| 4 | 0 | 7.386387E-02 | -3.3570477E-02 | 1.2203732E-02 | 9.682517E-03 | 8.7431999E-04 | -1.2179439E-03 | -9.2445163E-04 |
| 5 | 0 | -2.7520575E-02 | 6.7983374E-02 | -1.5152928E-02 | 2.9729475E-05 | 0 | 0 | 0 |
| 6 | 0 | 3.9132795E-02 | -5.6650187E-02 | 5.7078949E-02 | 1.0670505E-01 | 1.4658184E-05 | -9.5855639E-02 | -5.6986103E-02 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | -1.00000030654 | -3.9878167E-02 | -6.7597802E-02 | -2.6749893E-01 | 0 | 0 | 0 | 0 |
| 9 | 0 | -7.379953E-02 | 9.4484481E-02 | -7.4095574E-02 | 0 | 2.0683511E-02 | 9.0825138E-03 | -2.6312877E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -1.4043204E-01 | 2.7508992E+00 | 0 | 0 | 0 | 0 | 0 |
| 3 | -1.5398482E-07 | -9.2340568E-08 | -3.1584617E-08 | -6.7892996E-09 | -7.16837E-10 | 3.3352823E-10 | 0 |
| 4 | -4.8554779E-04 | -2.9836287E-04 | -2.3986395E-05 | 5.54115E-05 | -6.135039E-06 | -2.6281426E-06 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | -5.8655217E-02 | 0 | 1.6062322E-02 | 1.3200323E-01 | 1.4549135E-01 | 3.1627017E-02 | -6.9400047E-02 |
| 7 | 0 | 0 | 5E+00 | -4.3152153E-05 | 5.0316772E-05 | 9.5788285E-07 | -1.642981E-06 |
| 8 | 0 | 0 | -2.418703E+00 | -4.4845308E+00 | -2.1773579E+00 | 1.4877129E+00 | 0 |
| 9 | -5.2566713E-03 | 0 | -6.5442043E-04 | 3.5812212E-04 | 5.5149146E-04 | 4.2539773E-04 | 2.0124978E-04 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 1.3661845E-10 | 4.2632244E-11 | 2.4953488E-12 | -7.5365998E-12 |
| 4 | 5.9129031E-08 | 2.6842531E-07 | 2.6392422E-07 | 2.1576211E-07 |
| 5 | -1.9447676E-06 | -1.2247259E-06 | -2.715463E-07 | 4.2258858E-07 |
| 6 | 1.6921584E-01 | -2.1987059E-01 | -9.6024239E-01 | 8.8070586E-01 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 8.2390345E+00 | 2.4455762E-01 | -1.9020265E+01 | 1.0361449E+01 |
| 9 | 3.7908012E-05 | -2.597557E-05 | -4.5639461E-05 | 1.1767671E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.14 | mm | 0.006 | printed | lens table of Example 24 in text.md |
| f_element1 | focal length of element 1 in air |  | -8.41 | mm | 0.0673 | printed | lens table of Example 24 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.4 | mm | 0.051 | printed | lens table of Example 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
