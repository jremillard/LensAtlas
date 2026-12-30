# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11846757B2/example-5
- source: US11846757B2
- example: Example 5, in text.md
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
| 1 | infinity | -0.6161 | air | 0 in the patent, stop |
| 2 | 1.5575 | 0.96 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -14.321 | 0.05 | air | 2 in the patent, asphere |
| 4 | -931.319 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.458 | 0.2969 | air | 4 in the patent, asphere |
| 6 | 4.1893 | 0.2455 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 2.4689 | 0.4053 | air | 6 in the patent, asphere |
| 8 | 68.4332 | 0.23 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 3.9444 | 0.064 | air | 8 in the patent, asphere |
| 10 | 6.3003 | 0.2699 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | -31.337 | 1.3822 | air | 10 in the patent, asphere |
| 12 | -3.546 | 0.5062 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 1000 | 0.2575 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4025 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0799 | 2.73E-04 | -9.8E-05 | -1.51E-03 | 1.853E-03 | -1.02E-03 | 0 | 0 |
| 3 | -99 | -4.157E-02 | 1.9228E-01 | -2.1347E-01 | 1.0707E-01 | -2.085E-02 | 0 | 0 |
| 4 | -99 | -8.497E-02 | 3.4526E-01 | -3.7248E-01 | 1.9056E-01 | -3.921E-02 | 0 | 0 |
| 5 | 0.4074 | -4.064E-02 | 2.8362E-01 | -2.4068E-01 | 1.721E-01 | -8.382E-02 | 0 | 0 |
| 6 | 8.2825 | 2.5071E-02 | 1.6503E-01 | 1.2716E-02 | -4.592E-02 | 3.3585E-02 | 0 | 0 |
| 7 | -1.2285 | 3.8966E-02 | 5.2233E-02 | 2.5646E-01 | -3.9616E-01 | 3.4247E-01 | 0 | 0 |
| 8 | -99 | -2.6947E-01 | -1.3609E-01 | 9.2811E-02 | 1.1214E-01 | -2.2482E-01 | 0 | 0 |
| 9 | -36.3679 | -1.2062E-01 | -2.4502E-01 | 4.2099E-01 | -3.1734E-01 | 1.0528E-01 | 0 | 0 |
| 10 | 9.4764 | -6.6E-03 | 8.9727E-02 | -6.074E-02 | 1.502E-02 | -1.45E-03 | 0 | 0 |
| 11 | -99 | -1.135E-02 | 1.7049E-01 | -1.1254E-01 | 2.8983E-02 | -2.84E-03 | 0 | 0 |
| 12 | -44.5577 | -2.4575E-01 | 1.9915E-01 | -1.2906E-01 | 5.2125E-02 | -1.107E-02 | 1.121E-03 | -4.0371E-05 |
| 13 | 99 | -1.7316E-01 | 9.2369E-02 | -3.705E-02 | 5.454E-03 | 1.352E-03 | -6.3E-04 | 6.8432E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.14 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | lens table of Example 5 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.46 | mm | 0.0517 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.16 | mm | 0.0413 | printed | lens table of Example 5 in text.md |
| f_element3 | focal length of element 3 in air |  | -11.59 | mm | 0.0927 | printed | lens table of Example 5 in text.md |
| f_element4 | focal length of element 4 in air |  | -7.67 | mm | 0.0614 | printed | lens table of Example 5 in text.md |
| f_element5 | focal length of element 5 in air |  | 8.16 | mm | 0.0653 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.974 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- The focal length of the single lens `f_element5` differs from the table by 0.8 %, because the
  indices are printed with two decimals only. With indices inside this rounding, the same for all
  lenses of this maker, it follows within 0.5 %.
