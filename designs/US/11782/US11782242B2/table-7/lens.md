# Miniature camera lens, 8 elements, 6.67 mm, f/1.73

- lens: US11782242B2/table-7
- source: US11782242B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.67
- f_number: 1.73
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 6.67 mm at f/1.73, with a
half field of 41.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7602 behind surface 1, as printed in the patent.
- F-number 1.73 (focal length divided by entrance pupil diameter).
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8179 | 0.9235 | 1.55 / 56.1 | element 1, asphere |
| 2 | 13.3900 | 0.2156 | air | asphere |
| 3 | 5.8996 | 0.25 | 1.68 / 19.2 | element 2, asphere |
| 4 | 3.5774 | 0.2863 | air | asphere |
| 5 | 11.7999 | 0.3816 | 1.55 / 56.1 | element 3, asphere |
| 6 | 24.4386 | 0.2969 | air | asphere |
| 7 | -15.6866 | 0.6245 | 1.57 / 37.3 | element 4, asphere |
| 8 | -11.6571 | 0.1013 | air | asphere |
| 9 | 53.9045 | 0.3 | 1.68 / 19.2 | element 5, asphere |
| 10 | 63.9714 | 0.6292 | air | asphere |
| 11 | -65.9064 | 0.3836 | 1.57 / 37.3 | element 6, asphere |
| 12 | -140.4483 | 0.4526 | air | asphere |
| 13 | 3.7045 | 0.695 | 1.55 / 56.1 | element 7, asphere |
| 14 | 55.2758 | 0.9354 | air | asphere |
| 15 | -3.5785 | 0.5153 | 1.54 / 55.7 | element 8, asphere |
| 16 | 6.3201 | 0.1953 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.6445 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0025 | 5.8723E-04 | -1.787E-04 | 2.7986E-04 | -1.4529E-04 | 1.7595E-05 | 1.6191E-05 | -7.9781E-06 | 1.3621E-06 | -8.3281E-08 |
| 2 | 3.9278 | -6.5663E-03 | 3.2758E-03 | -1.4057E-04 | -1.4727E-03 | 1.4472E-03 | -7.3809E-04 | 2.172E-04 | -3.4754E-05 | 2.3471E-06 |
| 3 | 0.4606 | -2.6468E-02 | 1.2743E-02 | -2.9436E-03 | -9.6453E-04 | 1.4068E-03 | -7.5368E-04 | 2.3574E-04 | -4.1644E-05 | 3.2253E-06 |
| 4 | 0.1076 | -2.0497E-02 | 1.158E-02 | -2.371E-03 | -1.4413E-03 | 1.8327E-03 | -8.7136E-04 | 1.735E-04 | 7.0225E-06 | -5.5E-06 |
| 5 | -33.0153 | 3.6773E-04 | -2.5261E-03 | 4.4379E-03 | -5.4763E-03 | 4.1383E-03 | -1.7E-03 | 3.6178E-04 | -1.7E-05 | -3.899E-06 |
| 6 | 40.9491 | -5.4061E-03 | 1.0791E-05 | -4.3853E-03 | 4.5765E-03 | -2.2436E-03 | 2.8073E-04 | 2.6447E-04 | -1.1451E-04 | 1.389E-05 |
| 7 | 49.9619 | -6.6498E-03 | -1.2864E-02 | 1.667E-02 | -2.3161E-02 | 1.935E-02 | -1.0294E-02 | 3.3324E-03 | -5.869E-04 | 4.1367E-05 |
| 8 | 5.3392 | 9.92E-03 | -7.2634E-02 | 8.8139E-02 | -7.1592E-02 | 3.8523E-02 | -1.3835E-02 | 3.2196E-03 | -4.4081E-04 | 2.693E-05 |
| 9 | -99 | 6.364E-03 | -7.7531E-02 | 7.2681E-02 | -4.1573E-02 | 1.4852E-02 | -3.1032E-03 | 3.2067E-04 | -5.3277E-06 | -1.1397E-06 |
| 10 | 99 | 5.6018E-04 | -3.7161E-02 | 2.7511E-02 | -1.2373E-02 | 3.556E-03 | -6.0362E-04 | 4.7263E-05 | 6.192E-07 | -2.43E-07 |
| 11 | 9.2717 | -8.0241E-03 | 1.8631E-03 | -1.7882E-03 | 9.5977E-04 | -3.3261E-04 | 6.8906E-05 | -8.5253E-06 | 5.8882E-07 | -1.7216E-08 |
| 12 | -99 | -4.299E-02 | 1.5497E-02 | -5.2764E-03 | 1.698E-03 | -4.1931E-04 | 6.7893E-05 | -6.6024E-06 | 3.4808E-07 | -7.6372E-09 |
| 13 | -11.9934 | 6.9174E-03 | -8.1324E-03 | 2.3122E-03 | -6.0108E-04 | 1.1263E-04 | -1.4079E-05 | 1.1132E-06 | -4.9067E-08 | 8.9913E-10 |
| 14 | 31.8318 | 2.6803E-02 | -9.9623E-03 | 1.5776E-03 | -1.6593E-04 | 1.0733E-05 | -2.2584E-07 | -1.7776E-08 | 1.246E-09 | -2.2999E-11 |
| 15 | -2.4902 | -9.0025E-03 | 8.8325E-04 | 1.7604E-04 | -3.6327E-05 | 2.9675E-06 | -1.3589E-07 | 3.6591E-09 | -5.4279E-11 | 3.4247E-13 |
| 16 | 0.0246 | -2.4467E-02 | 4.4921E-03 | -7.3142E-04 | 8.4201E-05 | -6.379E-06 | 3.0628E-07 | -8.939E-09 | 1.4485E-10 | -1.0021E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.67 | mm | 0.0989 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.567 for 1.57 / 37.3, 1.678 for 1.68 / 19.2 the focal length is 6.671 mm
  and the rays meet; with the printed ones it is 6.581 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
