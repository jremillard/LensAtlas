# Miniature camera lens, 6 elements, 6.07 mm

- lens: US11846757B2/example-8
- source: US11846757B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.07
- f_number: not given
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.07 mm, with a half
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
| 1 | infinity | -0.563 | air | 0 in the patent, stop |
| 2 | 1.6117 | 0.96 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -8.777 | 0.0627 | air | 2 in the patent, asphere |
| 4 | -8.1833 | 0.2735 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -200 | 0.1577 | air | 4 in the patent, asphere |
| 6 | 14.1177 | 0.2378 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 2.0597 | 0.4526 | air | 6 in the patent, asphere |
| 8 | 14.7098 | 0.23 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 5.3646 | 0.1346 | air | 8 in the patent, asphere |
| 10 | 11.6551 | 0.2208 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | -63.9632 | 1.3601 | air | 10 in the patent, asphere |
| 12 | -3.4674 | 0.5501 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 500 | 0.2602 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.3998 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1018 | -2.9E-03 | 3.882E-03 | -8.47E-03 | 7.129E-03 | -2.76E-03 | 0 | 0 |
| 3 | -2.2081 | -4.411E-02 | 1.4978E-01 | -1.3843E-01 | 5.2814E-02 | -6.58E-03 | 0 | 0 |
| 4 | 33.0541 | -6.658E-02 | 2.4646E-01 | -2.1101E-01 | 7.8822E-02 | -8.78E-03 | 0 | 0 |
| 5 | -99 | -9.17E-03 | 1.6279E-01 | -5.754E-02 | 1.9613E-02 | -2.341E-02 | 0 | 0 |
| 6 | 99 | 5.9172E-02 | 1.2279E-01 | 3.0312E-02 | -7.68E-03 | -1.3E-03 | 0 | 0 |
| 7 | -1.8769 | 4.3782E-02 | 2.9529E-02 | 2.5409E-01 | -4.1034E-01 | 4.114E-01 | 0 | 0 |
| 8 | -86.2724 | -2.7803E-01 | -2.281E-02 | -1.9021E-01 | 5.078E-01 | -3.9446E-01 | 0 | 0 |
| 9 | -36.3707 | -1.8946E-01 | -4.836E-02 | 1.9584E-01 | -1.392E-01 | 3.6491E-02 | 0 | 0 |
| 10 | 31.0978 | -3.165E-02 | 1.6497E-01 | -1.3188E-01 | 4.2449E-02 | -5.18E-03 | 0 | 0 |
| 11 | -99 | -5.09E-03 | 1.4391E-01 | -9.917E-02 | 2.6071E-02 | -2.57E-03 | 0 | 0 |
| 12 | -49.5213 | -2.4153E-01 | 2.1242E-01 | -1.4669E-01 | 6.4479E-02 | -1.578E-02 | 2.004E-03 | -1.0395E-04 |
| 13 | 99 | -1.6871E-01 | 1.0139E-01 | -5.007E-02 | 1.315E-02 | -1.14E-03 | -1.9E-04 | 3.5425E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.07 | mm | 0.14 | printed | lens table of Example 8 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | lens table of Example 8 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.3 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -12.79 | mm | 0.102 | printed | lens table of Example 8 in text.md |
| f_element3 | focal length of element 3 in air |  | -4.44 | mm | 0.0355 | printed | lens table of Example 8 in text.md |
| f_element4 | focal length of element 4 in air |  | -15.59 | mm | 0.125 | printed | lens table of Example 8 in text.md |
| f_element5 | focal length of element 5 in air |  | 15.3 | mm | 0.122 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.969 mm and the patent prints 6.07. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
