# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11846757B2/example-4
- source: US11846757B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: not given
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.08 mm, with a half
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
| 1 | infinity | -0.6025 | air | 0 in the patent, stop |
| 2 | 1.5382 | 0.9482 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -19.6359 | 0.05 | air | 2 in the patent, asphere |
| 4 | 38.2514 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.2613 | 0.3582 | air | 4 in the patent, asphere |
| 6 | 4.3785 | 0.2236 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 2.6492 | 0.4573 | air | 6 in the patent, asphere |
| 8 | -7.8831 | 0.23 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 33.5598 | 0.05 | air | 8 in the patent, asphere |
| 10 | 21.0806 | 0.2911 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | -20 | 1.2436 | air | 10 in the patent, asphere |
| 12 | -3.7981 | 0.5581 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 500 | 0.2605 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.3995 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.079 | 1.22E-04 | -1.51E-03 | 1.16E-03 | -1.6E-04 | -4.9E-04 | 0 | 0 |
| 3 | 35.1466 | -4.969E-02 | 1.9895E-01 | -2.232E-01 | 1.1665E-01 | -2.394E-02 | 0 | 0 |
| 4 | 99 | -7.767E-02 | 3.0537E-01 | -3.311E-01 | 1.7633E-01 | -3.87E-02 | 0 | 0 |
| 5 | 1.1944 | -1.386E-02 | 2.1075E-01 | -2.0011E-01 | 2.1021E-01 | -1.0881E-01 | 0 | 0 |
| 6 | 8.4384 | 4.0115E-02 | 7.2387E-02 | 9.9832E-02 | -1.134E-02 | -1.155E-02 | 0 | 0 |
| 7 | -1.6601 | 5.6109E-02 | -3.479E-02 | 3.1746E-01 | -3.1533E-01 | 2.8285E-01 | 0 | 0 |
| 8 | -99 | -1.307E-01 | -4.184E-01 | 2.9452E-01 | 1.8113E-01 | -2.8977E-01 | 0 | 0 |
| 9 | -99 | 1.0044E-01 | -5.9602E-01 | 7.3001E-01 | -4.176E-01 | 9.5158E-02 | 0 | 0 |
| 10 | -99 | 4.9088E-02 | 3.6659E-02 | -2.779E-02 | 4.265E-03 | -5.6E-06 | 0 | 0 |
| 11 | -99 | -7.615E-02 | 2.0392E-01 | -1.15E-01 | 2.6777E-02 | -2.4E-03 | 0 | 0 |
| 12 | -59.0626 | -2.4549E-01 | 1.8184E-01 | -9.834E-02 | 3.42E-02 | -6.28E-03 | 5.15E-04 | -1.0951E-05 |
| 13 | -99 | -1.6058E-01 | 6.6488E-02 | -1.433E-02 | -3.33E-03 | 2.878E-03 | -6.9E-04 | 6.0583E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.14 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.65 | mm | 0.0212 | printed | lens table of Example 4 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.89 | mm | 0.0551 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.36 | mm | 0.0429 | printed | lens table of Example 4 in text.md |
| f_element3 | focal length of element 3 in air |  | -12.86 | mm | 0.103 | printed | lens table of Example 4 in text.md |
| f_element4 | focal length of element 4 in air |  | -11.66 | mm | 0.0933 | printed | lens table of Example 4 in text.md |
| f_element5 | focal length of element 5 in air |  | 15.96 | mm | 0.128 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.976 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
