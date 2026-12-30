# Miniature camera lens, 6 elements, 5.88 mm

- lens: US11644649B2/table-2
- source: US11644649B2
- example: Table 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.88
- f_number: not given
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.88 mm, with a half
field of 23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2789 behind surface 4, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6786 | 0.8353 | 1.55 / 56.1 | element 1, asphere |
| 2 | 95.3012 | 0.03 | air | asphere |
| 3 | 6.3737 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1842 | 0.3089 | air | asphere |
| 5 | 2.1435 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 6 | 2.0879 | 0.4695 | air | asphere |
| 7 | -7.4622 | 0.3225 | 1.65 / 23.5 | element 4, asphere |
| 8 | -3.7281 | 0.969 | air | asphere |
| 9 | -2.4937 | 0.21 | 1.55 / 56.1 | element 5, asphere |
| 10 | -4.8812 | 0.8728 | air | asphere |
| 11 | -2.7998 | 0.2878 | 1.55 / 56.1 | element 6, asphere |
| 12 | -8.6801 | 0.287 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.2872 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0634 | -4.2582E-03 | 1.6825E-03 | -8.0995E-03 | 1.6796E-02 | -1.8409E-02 | 8.6347E-03 | -1.5101E-03 |
| 2 | 99 | -3.617E-02 | 1.7683E-01 | -3.7406E-01 | 4.239E-01 | -2.5831E-01 | 8.011E-02 | -9.9525E-03 |
| 3 | 7.9293 | -6.0464E-02 | 1.682E-01 | -3.3883E-01 | 3.9113E-01 | -1.9181E-01 | 1.6188E-02 | 8.8062E-03 |
| 4 | 0.5036 | -2.1117E-02 | 5.8446E-03 | 3.2881E-02 | 7.0466E-02 | -5.0782E-02 | 8.668E-02 | -8.4582E-02 |
| 5 | -0.3843 | -3.0383E-02 | -1.0942E-01 | 3.3132E-01 | -3.2102E-01 | 5.1192E-01 | -4.2698E-01 | 1.0402E-01 |
| 6 | 0.2045 | -3.3342E-02 | -9.4929E-02 | 1.9978E-01 | 1.9881E-01 | -6.3976E-01 | 9.0328E-01 | -4.6928E-01 |
| 7 | -33.2814 | -2.0375E-02 | 8.5357E-03 | -2.1299E-01 | 5.5531E-01 | -7.2471E-01 | 5.0316E-01 | -1.3675E-01 |
| 8 | 1.6424 | -9.0181E-05 | -2.5674E-02 | -2.4324E-02 | 1.0278E-02 | 6.5402E-02 | -9.9224E-02 | 4.4117E-02 |
| 9 | 3.0181 | 2.5048E-02 | -1.4811E-01 | 4.9647E-02 | 5.1803E-02 | -8.3869E-02 | 3.2472E-02 | 4.0855E-03 |
| 10 | 3.9027 | 5.5949E-02 | -1.5161E-01 | 1.1723E-01 | -5.3687E-02 | 1.0791E-02 | 2.8484E-03 | -1.1526E-03 |
| 11 | -0.3171 | 2.5343E-03 | -8.7484E-03 | 1.2141E-02 | -6.5424E-03 | 2.056E-03 | -3.3183E-04 | 2.1208E-05 |
| 12 | 0.7174 | -5.6017E-02 | 1.0688E-02 | -1.0734E-03 | 2.5977E-04 | -8.9456E-05 | 5.0073E-06 | 1.4183E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.88 | mm | 0.0235 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
