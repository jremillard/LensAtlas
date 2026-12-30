# Miniature camera lens, 6 elements, 3.5 mm

- lens: US11886039B2/example-4
- source: US11886039B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: not given
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 3.5 mm, with a half field of
21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3419 | air | 0 in the patent, stop |
| 2 | 1.2221 | 0.5707 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 5.0658 | 0.0494 | air | 2 in the patent, asphere |
| 4 | -2719.9 | 0.2 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 5.0174 | 0.2097 | air | 4 in the patent, asphere |
| 6 | 8.2712 | 0.193 | 1.65 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 7.5193 | 0.2178 | air | 6 in the patent, asphere |
| 8 | -11.4739 | 0.3121 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -5.7273 | 0.4385 | air | 8 in the patent, asphere |
| 10 | 3.3113 | 0.3864 | 1.62 / 25.9 | 9 in the patent, element 5, asphere |
| 11 | -1000 | 0.4712 | air | 10 in the patent, asphere |
| 12 | -1.5533 | 0.3739 | 1.54 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 8.4165 | 0.1753 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.29 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.5E-03 | 7.3321E-02 | -3.6423E-01 | 1.044E+00 | -1.7462E+00 | 1.5398E+00 | -6.4253E-01 |
| 3 | 0 | -1.7355E-01 | 1.4567E-01 | 9.3076E-01 | -5.0465E+00 | 1.3589E+01 | -2.2593E+01 | 2.1555E+01 |
| 4 | 0 | -1.5038E-01 | 5.4654E-01 | 2.7515E-01 | -4.686E+00 | 1.464E+01 | -2.52E+01 | 2.5036E+01 |
| 5 | 0 | -1.23E-02 | 3.6608E-01 | 1.5476E+00 | -1.3306E+01 | 4.8054E+01 | -9.727E+01 | 1.0738E+02 |
| 6 | 0 | -3.2221E-01 | -2.295E-02 | 3.7669E+00 | -3.2295E+01 | 1.3054E+02 | -2.9213E+02 | 3.4666E+02 |
| 7 | 0 | -2.819E-01 | 4.5036E-02 | 1.6217E+00 | -9.9876E+00 | 2.8706E+01 | -4.5439E+01 | 3.8251E+01 |
| 8 | 87.2216 | -2.2353E-01 | 7.7497E-02 | 7.6465E-01 | -2.9713E+00 | 6.3319E+00 | -7.8353E+00 | 5.5704E+00 |
| 9 | -0.7093 | -2.4112E-01 | 2.3427E-02 | 6.3391E-01 | -1.8355E+00 | 3.1419E+00 | -3.0357E+00 | 1.6183E+00 |
| 10 | -50.4493 | 1.1462E-01 | -4.0166E-01 | 3.304E-01 | -1.4451E-01 | -2.649E-02 | 6.2546E-02 | -2.718E-02 |
| 11 | 95 | 1.3545E-01 | -2.3856E-01 | 1.947E-02 | 1.8897E-01 | -2.199E-01 | 1.2393E-01 | -3.812E-02 |
| 12 | -1.3536 | -1.921E-02 | -7.38E-03 | 6.761E-03 | 1.0875E-02 | -8.86E-03 | 2.793E-03 | -4.6E-04 |
| 13 | -29.5355 | -1.4142E-01 | 9.11E-02 | -5.466E-02 | 2.6391E-02 | -8.49E-03 | 1.65E-03 | -1.8E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | -8.9596E+00 | 0 |
| 4 | -1.0874E+01 | 0 |
| 5 | -4.897E+01 | 0 |
| 6 | -1.7558E+02 | 9.673E+00 |
| 7 | -1.3031E+01 | 0 |
| 8 | -2.1196E+00 | 3.3589E-01 |
| 9 | -4.4686E-01 | 5.0076E-02 |
| 10 | 5.058E-03 | -3.6E-04 |
| 11 | 6.092E-03 | -4E-04 |
| 12 | 3.84E-05 | -1.3E-06 |
| 13 | 1.08E-05 | -2.5E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_element6 | focal length of element 6 in air |  | -2.41 | mm | 0.0193 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -7.39 | mm | 0.0591 | printed | lens table of Example 4 in text.md |
| f_element3 | focal length of element 3 in air |  | -142.67 | mm | 1.14 | printed | lens table of Example 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 20.55 | mm | 0.164 | printed | lens table of Example 4 in text.md |
| f_element5 | focal length of element 5 in air |  | 5.33 | mm | 0.0426 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
