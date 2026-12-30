# Miniature camera lens, 7 elements, 5.31 mm, f/1.99

- lens: US11460672B2/example-2
- source: US11460672B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.36
- f_number: 1.99
- half_field_deg: 50.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 5.36 mm at f/1.99, with a half field
of 50.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1786 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.5075 | 0.3 | 1.68 / 19.24 | element 1, asphere |
| 2 | -9.0034 | 0.03 | air | asphere |
| 3 | 2.9641 | 0.5535 | 1.55 / 56.11 | element 2, asphere |
| 4 | 5.6102 | 0.4989 | air | asphere |
| 5 | 65.5921 | 0.85 | 1.55 / 56.11 | element 3, asphere |
| 6 | -4.268 | 1.1194 | air | asphere |
| 7 | -2.0029 | 0.3 | 1.68 / 19.24 | element 4, asphere |
| 8 | -3.8541 | 0.03 | air | asphere |
| 9 | -16.4549 | 0.7107 | 1.55 / 56.11 | element 5, asphere |
| 10 | -17.6746 | 0.03 | air | asphere |
| 11 | 2.301 | 0.4961 | 1.67 / 20.37 | element 6, asphere |
| 12 | 4.0061 | 0.8295 | air | asphere |
| 13 | 2.2289 | 0.7661 | 1.54 / 55.87 | element 7, asphere |
| 14 | 1.5281 | 0.8862 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.17 |  |
| 16 | infinity | 0.2769 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -88.2698 | 9.6452E-03 | 8.4842E-03 | -7.3186E-03 | 4.8511E-03 | -2.425E-03 | 8.088E-04 | -1.7018E-04 | 2.0263E-05 | -1.0347E-06 |
| 2 | -99 | 1.938E-02 | 1.5772E-02 | -2.3513E-02 | 2.5085E-02 | -1.778E-02 | 8.0685E-03 | -2.263E-03 | 3.5436E-04 | -2.3533E-05 |
| 3 | 0.3291 | -2.2751E-02 | 2.621E-02 | -4.3095E-02 | 5.0654E-02 | -4.0373E-02 | 2.0808E-02 | -6.5831E-03 | 1.1377E-03 | -7.7021E-05 |
| 4 | 3.1803 | -3.1664E-02 | 8.4116E-03 | -6.1857E-03 | 6.5401E-03 | -7.1679E-03 | 5.5525E-03 | -2.3914E-03 | 4.797E-04 | -1.8235E-05 |
| 5 | -99 | -1.7576E-02 | -6.7068E-03 | 6.9548E-03 | -1.2446E-02 | 1.2709E-02 | -8.3064E-03 | 3.4222E-03 | -8.29E-04 | 9.5163E-05 |
| 6 | 0.2852 | -1.7481E-02 | -1.2124E-02 | 1.9217E-02 | -2.7584E-02 | 2.4722E-02 | -1.408E-02 | 4.9223E-03 | -9.6675E-04 | 8.1688E-05 |
| 7 | 0.0365 | 4.3814E-03 | -3.5164E-02 | 2.8693E-02 | -7.1867E-03 | -3.8324E-03 | 4.5716E-03 | -1.8682E-03 | 3.5531E-04 | -2.5836E-05 |
| 8 | 0.502 | 1.0663E-01 | -1.8532E-01 | 1.4045E-01 | -7.0143E-02 | 2.45E-02 | -5.7793E-03 | 8.671E-04 | -7.4987E-05 | 2.9078E-06 |
| 9 | -95.2998 | 1.4707E-01 | -1.6849E-01 | 1.2105E-01 | -6.1632E-02 | 2.1583E-02 | -5.049E-03 | 7.506E-04 | -6.4031E-05 | 2.3823E-06 |
| 10 | 34.3725 | -6.9484E-02 | 6.4131E-02 | -2.8722E-02 | 6.3305E-03 | -5.1972E-04 | -6.2941E-05 | 1.8632E-05 | -1.5991E-06 | 4.7751E-08 |
| 11 | -4.789 | 1.6936E-02 | -1.4269E-02 | 7.5337E-04 | 1.4586E-03 | -6.1109E-04 | 1.1785E-04 | -1.2467E-05 | 7.0065E-07 | -1.6396E-08 |
| 12 | -0.4202 | 4.6531E-02 | -4.5823E-02 | 1.6784E-02 | -3.7691E-03 | 5.4256E-04 | -5.0096E-05 | 2.8673E-06 | -9.2469E-08 | 1.2819E-09 |
| 13 | -0.9623 | -9.3897E-02 | 9.6134E-03 | -1.7507E-04 | -5.1848E-05 | 6.2891E-06 | -3.9494E-07 | 1.5648E-08 | -3.6951E-10 | 3.9361E-12 |
| 14 | -0.9972 | -1.0007E-01 | 2.0126E-02 | -2.9121E-03 | 2.9079E-04 | -1.9684E-05 | 8.8033E-07 | -2.4789E-08 | 3.9681E-10 | -2.7479E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.36 | mm | 0.072 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.1 %
  short (5.302 instead of 5.36 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 5.366 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
