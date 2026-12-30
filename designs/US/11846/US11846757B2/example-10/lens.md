# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11846757B2/example-10
- source: US11846757B2
- example: Example 10, in text.md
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
| 1 | infinity | -0.6165 | air | 0 in the patent, stop |
| 2 | 1.5525 | 0.9594 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -21.7569 | 0.05 | air | 2 in the patent, asphere |
| 4 | 33.9687 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.325 | 0.3478 | air | 4 in the patent, asphere |
| 6 | 4.39 | 0.2312 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 2.6121 | 0.4998 | air | 6 in the patent, asphere |
| 8 | -7.3269 | 0.2 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -20.1327 | 0.05 | air | 8 in the patent, asphere |
| 10 | -1000 | 0.2862 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | -20 | 1.2317 | air | 10 in the patent, asphere |
| 12 | -3.6878 | 0.5539 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 500 | 0.2605 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.3995 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0831 | -1.6E-04 | -1.27E-03 | 5.23E-04 | 4.35E-04 | -6.9E-04 | 0 | 0 |
| 3 | 59.8981 | -5.502E-02 | 2.0808E-01 | -2.2809E-01 | 1.159E-01 | -2.302E-02 | 0 | 0 |
| 4 | 99 | -7.808E-02 | 3.0869E-01 | -3.2913E-01 | 1.7115E-01 | -3.626E-02 | 0 | 0 |
| 5 | 1.7477 | -9.67E-03 | 2.0594E-01 | -2.0104E-01 | 2.1862E-01 | -1.084E-01 | 0 | 0 |
| 6 | 7.5835 | 4.9123E-02 | 3.6572E-02 | 1.4825E-01 | -6.139E-02 | 1.2892E-02 | 0 | 0 |
| 7 | -1.6441 | 6.9186E-02 | -7.784E-02 | 3.8918E-01 | -4.1047E-01 | 3.225E-01 | 0 | 0 |
| 8 | -99 | -7.402E-02 | -5.6642E-01 | 4.3379E-01 | 1.353E-01 | -2.7838E-01 | 0 | 0 |
| 9 | 70.4244 | 2.0713E-01 | -8.22E-01 | 9.6443E-01 | -5.4145E-01 | 1.2108E-01 | 0 | 0 |
| 10 | 99 | 7.1455E-02 | 2.1471E-02 | -2.096E-02 | 2.689E-03 | 1.18E-04 | 0 | 0 |
| 11 | -13.09 | -9.426E-02 | 2.2293E-01 | -1.2239E-01 | 2.8113E-02 | -2.49E-03 | 0 | 0 |
| 12 | -50.9495 | -2.5066E-01 | 1.7956E-01 | -9.463E-02 | 3.1771E-02 | -5.24E-03 | 2.85E-04 | 7.9811E-06 |
| 13 | 99 | -1.6966E-01 | 7.6178E-02 | -2.16E-02 | -1.6E-04 | 2.12E-03 | -6E-04 | 5.7053E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.14 | printed | lens table of Example 10 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | lens table of Example 10 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.7 | mm | 0.0536 | printed | lens table of Example 10 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.54 | mm | 0.0443 | printed | lens table of Example 10 in text.md |
| f_element3 | focal length of element 3 in air |  | -12.37 | mm | 0.099 | printed | lens table of Example 10 in text.md |
| f_element4 | focal length of element 4 in air |  | -21.19 | mm | 0.17 | printed | lens table of Example 10 in text.md |
| f_element5 | focal length of element 5 in air |  | 31.64 | mm | 0.253 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.975 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
