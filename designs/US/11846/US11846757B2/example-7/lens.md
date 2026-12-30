# Miniature camera lens, 6 elements, 6.07 mm

- lens: US11846757B2/example-7
- source: US11846757B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.07
- f_number: not given
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.07 mm, with a half
field of 24.2 degrees.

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
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6174 | air | 0 in the patent, stop |
| 2 | 1.5488 | 0.96 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -22.0271 | 0.05 | air | 2 in the patent, asphere |
| 4 | 40.1078 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.4771 | 0.3343 | air | 4 in the patent, asphere |
| 6 | 4.454 | 0.2439 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 2.6282 | 0.472 | air | 6 in the patent, asphere |
| 8 | -12.9056 | 0.23 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 29.2544 | 0.0627 | air | 8 in the patent, asphere |
| 10 | -1000 | 0.2864 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | -20 | 1.1876 | air | 10 in the patent, asphere |
| 12 | -3.8902 | 0.583 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 500 | 0.2605 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.3995 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0814 | -6.6E-04 | -4E-04 | -3.7E-04 | 1.102E-03 | -9.4E-04 | 0 | 0 |
| 3 | 55.7334 | -4.916E-02 | 1.9938E-01 | -2.2582E-01 | 1.175E-01 | -2.371E-02 | 0 | 0 |
| 4 | 99 | -7.336E-02 | 2.9031E-01 | -3.1623E-01 | 1.6871E-01 | -3.641E-02 | 0 | 0 |
| 5 | 1.0353 | -7.73E-03 | 1.8703E-01 | -1.8446E-01 | 2.1659E-01 | -1.1304E-01 | 0 | 0 |
| 6 | 9.0395 | 5.4174E-02 | 1.8803E-02 | 1.8624E-01 | -8.359E-02 | 2.2956E-02 | 0 | 0 |
| 7 | -1.6116 | 7.1153E-02 | -1.2875E-01 | 5.6357E-01 | -6.6874E-01 | 5.214E-01 | 0 | 0 |
| 8 | -99 | -1.0475E-01 | -5.3112E-01 | 3.2833E-01 | 3.1546E-01 | -3.8015E-01 | 0 | 0 |
| 9 | 99 | 1.5322E-01 | -7.5787E-01 | 9.2027E-01 | -5.0737E-01 | 1.0735E-01 | 0 | 0 |
| 10 | -99 | 6.3653E-02 | 2.9655E-02 | -2.454E-02 | 2.471E-03 | 3.46E-04 | 0 | 0 |
| 11 | -99 | -9.792E-02 | 2.2444E-01 | -1.243E-01 | 2.8794E-02 | -2.57E-03 | 0 | 0 |
| 12 | -58.2276 | -2.5109E-01 | 1.867E-01 | -1.1169E-01 | 4.4883E-02 | -9.76E-03 | 1.023E-03 | -3.8639E-05 |
| 13 | -99 | -1.736E-01 | 8.762E-02 | -3.571E-02 | 7.374E-03 | 6.88E-05 | -3.3E-04 | 4.2791E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.07 | mm | 0.13 | printed | lens table of Example 7 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | lens table of Example 7 in text.md |
| f_element6 | focal length of element 6 in air |  | -7.06 | mm | 0.0565 | printed | lens table of Example 7 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.72 | mm | 0.0458 | printed | lens table of Example 7 in text.md |
| f_element3 | focal length of element 3 in air |  | -12.31 | mm | 0.0985 | printed | lens table of Example 7 in text.md |
| f_element4 | focal length of element 4 in air |  | -16.35 | mm | 0.131 | printed | lens table of Example 7 in text.md |
| f_element5 | focal length of element 5 in air |  | 31.64 | mm | 0.253 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.972 mm and the patent prints 6.07. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
