# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11846757B2/example-6
- source: US11846757B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: not given
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.08 mm, with a half
field of 24.1 degrees.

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
- Half field: 24.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6101 | air | 0 in the patent, stop |
| 2 | 1.5534 | 0.96 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -16.821 | 0.05 | air | 2 in the patent, asphere |
| 4 | 34.777 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.2132 | 0.4054 | air | 4 in the patent, asphere |
| 6 | -500 | 0.2262 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 6.2613 | 0.3454 | air | 6 in the patent, asphere |
| 8 | 43.4958 | 0.23 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 4.0924 | 0.0636 | air | 8 in the patent, asphere |
| 10 | 5.6757 | 0.2956 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | -269.224 | 1.4157 | air | 10 in the patent, asphere |
| 12 | -3.4343 | 0.4182 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 1000 | 0.2604 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.3996 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0856 | -1.68E-03 | 3.495E-03 | -7.12E-03 | 5.57E-03 | -2.06E-03 | 0 | 0 |
| 3 | -33.5253 | -3.173E-02 | 1.3938E-01 | -1.3895E-01 | 6.0056E-02 | -9.79E-03 | 0 | 0 |
| 4 | 99 | -6.231E-02 | 2.2901E-01 | -1.9422E-01 | 7.0602E-02 | -8.82E-03 | 0 | 0 |
| 5 | -0.1786 | -2.245E-02 | 1.8536E-01 | -1.3747E-01 | 1.6886E-01 | -9.856E-02 | 0 | 0 |
| 6 | -99 | 5.5145E-02 | 9.1202E-02 | 1.2963E-01 | -1.1003E-01 | 4.7092E-02 | 0 | 0 |
| 7 | -2.6527 | 4.7672E-02 | -4.492E-02 | 4.3584E-01 | -5.7229E-01 | 3.8165E-01 | 0 | 0 |
| 8 | -99 | -2.0973E-01 | -2.4979E-01 | 2.2628E-01 | 5.1911E-02 | -1.8305E-01 | 0 | 0 |
| 9 | -22.9693 | -8.637E-02 | -2.7208E-01 | 4.3856E-01 | -2.9435E-01 | 8.0232E-02 | 0 | 0 |
| 10 | 6.2894 | -2.693E-02 | 1.0515E-01 | -7.194E-02 | 2.0759E-02 | -2.53E-03 | 0 | 0 |
| 11 | -99 | -3.274E-02 | 1.5455E-01 | -9.303E-02 | 2.3218E-02 | -2.36E-03 | 0 | 0 |
| 12 | -46.4494 | -2.544E-01 | 1.9107E-01 | -9.674E-02 | 2.9103E-02 | -4.18E-03 | 1.86E-04 | 6.4266E-06 |
| 13 | -99 | -1.7988E-01 | 9.7008E-02 | -3.873E-02 | 8.768E-03 | -7.2E-04 | -1.2E-04 | 2.5017E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.15 | printed | lens table of Example 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.65 | mm | 0.0212 | printed | lens table of Example 6 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.26 | mm | 0.0501 | printed | lens table of Example 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.32 | mm | 0.0426 | printed | lens table of Example 6 in text.md |
| f_element3 | focal length of element 3 in air |  | -11.31 | mm | 0.0905 | printed | lens table of Example 6 in text.md |
| f_element4 | focal length of element 4 in air |  | -8.28 | mm | 0.0662 | printed | lens table of Example 6 in text.md |
| f_element5 | focal length of element 5 in air |  | 8.62 | mm | 0.069 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.968 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
