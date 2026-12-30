# Miniature camera lens, 7 elements, 4.15 mm

- lens: US11953655B2/example-6
- source: US11953655B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: not given
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.15 mm, with a half field of 40.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.6046 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3748 | 0.746 | 1.81 / 46.6 | element 1, asphere |
| 2 | 7.6745 | 0.04 | air | asphere |
| 3 | 3.3903 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.7461 | 0.1847 | air | asphere |
| 5 | 4.0685 | 0.507 | 1.55 / 56.1 | element 3, asphere |
| 6 | 30.1448 | 0.3709 | air | asphere |
| 7 | 180.0662 | 0.3859 | 1.55 / 56.1 | element 4, asphere |
| 8 | 154.4671 | 0.205 | air | asphere |
| 9 | -400 | 0.25 | 1.67 / 20.4 | element 5, asphere |
| 10 | 10.9997 | 0.2256 | air | asphere |
| 11 | 3.8667 | 0.5958 | 1.55 / 56.1 | element 6, asphere |
| 12 | -2.7902 | 0.3692 | air | asphere |
| 13 | -5.6659 | 0.3169 | 1.54 / 55.8 | element 7, asphere |
| 14 | 2.2415 | 0.368 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.2 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0581 | -4.3053E-03 | 1.2721E-02 | -3.2213E-02 | 4.7849E-02 | -4.3885E-02 | 2.4954E-02 | -8.595E-03 |
| 2 | -2.0416 | -3.4072E-02 | 1.7869E-01 | -3.3711E-01 | 3.81E-01 | -2.7739E-01 | 1.2938E-01 | -3.6699E-02 |
| 3 | -0.5882 | -1.2974E-01 | 3.7301E-01 | -6.7786E-01 | 7.709E-01 | -5.7926E-01 | 2.8428E-01 | -8.6604E-02 |
| 4 | -0.9551 | -1.088E-01 | 1.8774E-01 | -2.8227E-01 | 2.5344E-01 | -1.3264E-01 | 2.8498E-02 | 5.8527E-03 |
| 5 | 0.0135 | -6.001E-03 | 5.0026E-02 | -4.5896E-02 | 2.9929E-02 | 1.6735E-02 | -3.9655E-02 | 2.8341E-02 |
| 6 | 24 | -2.5466E-03 | -6.0341E-02 | 2.8644E-01 | -6.9604E-01 | 1.0823E+00 | -1.0507E+00 | 6.2252E-01 |
| 7 | -100 | -6.1196E-02 | -5.9983E-02 | 1.456E-01 | -3.5426E-01 | 5.7086E-01 | -6.0398E-01 | 3.9926E-01 |
| 8 | -45.4561 | -2.257E-02 | -2.2841E-01 | 5.1436E-01 | -7.8774E-01 | 7.1369E-01 | -3.875E-01 | 1.2709E-01 |
| 9 | -81.4026 | 2.0443E-02 | -4.4474E-01 | 1.0463E+00 | -1.3273E+00 | 9.5304E-01 | -3.8939E-01 | 8.5527E-02 |
| 10 | -56.6175 | 3.434E-02 | -6.3017E-01 | 1.2588E+00 | -1.34E+00 | 8.6358E-01 | -3.4621E-01 | 8.4355E-02 |
| 11 | -34.8418 | 2.2861E-01 | -6.2447E-01 | 7.8815E-01 | -6.2374E-01 | 3.28E-01 | -1.151E-01 | 2.5473E-02 |
| 12 | -12.4835 | 1.6067E-01 | -1.8801E-01 | 3.9791E-02 | 6.5303E-02 | -5.726E-02 | 2.0967E-02 | -4.0578E-03 |
| 13 | -100 | -8.7896E-02 | -1.1041E-01 | 1.3014E-01 | -5.9094E-02 | 1.5356E-02 | -2.4754E-03 | 2.457E-04 |
| 14 | -1.5335 | -2.0054E-01 | 7.5709E-02 | -1.3838E-02 | -1.7509E-03 | 1.5661E-03 | -3.7887E-04 | 4.6968E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.6476E-03 | -1.358E-04 |
| 2 | 5.5851E-03 | -3.3087E-04 |
| 3 | 1.4609E-02 | -1.0143E-03 |
| 4 | -5.1396E-03 | 1.0313E-03 |
| 5 | -1.0089E-02 | 1.5464E-03 |
| 6 | -2.0407E-01 | 2.8519E-02 |
| 7 | -1.4773E-01 | 2.3165E-02 |
| 8 | -2.4163E-02 | 2.1393E-03 |
| 9 | -8.4382E-03 | 1.838E-04 |
| 10 | -1.1426E-02 | 6.5911E-04 |
| 11 | -3.1572E-03 | 1.6518E-04 |
| 12 | 4.0745E-04 | -1.6764E-05 |
| 13 | -1.3798E-05 | 3.36E-07 |
| 14 | -2.9992E-06 | 7.782E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | lens table of Example 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 4 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_element7 | focal length of element 7 in air |  | -2.94 | mm | 0.0235 | printed | lens table of Example 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.73 | mm | 0.0458 | printed | lens table of Example 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 8.55 | mm | 0.0684 | printed | lens table of Example 6 in text.md |
| f_element4 | focal length of element 4 in air |  | -1999.67 | mm | 16 | printed | lens table of Example 6 in text.md |
| f_element5 | focal length of element 5 in air |  | -16.03 | mm | 0.128 | printed | lens table of Example 6 in text.md |
| f_element6 | focal length of element 6 in air |  | 3.07 | mm | 0.0246 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.12251),
  `f_element6` (calculated 3.04339). The patent means something else, or the number was misread.
