# Miniature camera lens, 6 elements, 4.21 mm, f/2.2

- lens: US8885268B2/embodiment-4
- source: US8885268B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 2.2
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image collecting
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.21 mm at f/2.2, with a
half field of 34.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.272 | air | stop |
| 2 | 1.682 | 0.573 | 1.535 / 56.3 | element 1, asphere |
| 3 | -35.92 | 0.03 | air | asphere |
| 4 | 3.131 | 0.221 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.627 | 0.332 | air | asphere |
| 6 | -12.178 | 0.3 | 1.544 / 55.9 | element 3, asphere |
| 7 | -66.667 | 0.125 | air | asphere |
| 8 | 14.245 | 0.245 | 1.544 / 55.9 | element 4, asphere |
| 9 | -4.027 | 0.487 | air | asphere |
| 10 | -0.793 | 0.3 | 1.632 / 23.4 | element 5, asphere |
| 11 | -1.089 | 0.024 | air | asphere |
| 12 | 1.979 | 0.994 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.908 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10615 | 4.1308E-04 | 2.1693E-02 | -4.8647E-02 | -1.303E-02 | 9.8487E-02 | -7.7512E-02 | 0 |
| 3 | -66.567 | -6.4069E-02 | 1.5537E-01 | -1.6144E-01 | 1.1494E-02 | 4.5857E-02 | -3.6527E-02 | -6.8644E-09 |
| 4 | -34.059 | -8.0013E-02 | 8.9032E-02 | 5.4498E-02 | -1.7154E-01 | 4.8755E-02 | 1.5158E-02 | -5.2009E-04 |
| 5 | -5.3817 | -2.2565E-02 | 5.7639E-03 | 1.795E-01 | -2.7242E-01 | 1.5378E-01 | -2.4257E-02 | 1.2345E-03 |
| 6 | -72.774 | -3.0566E-02 | -3.1641E-02 | -5.9873E-03 | 5.3973E-02 | -1.6291E-03 | -1.8704E-08 | -1.1616E-04 |
| 7 | -90 | -7.8672E-02 | -4.8579E-02 | 2.7254E-02 | -2.5481E-02 | -1.8195E-03 | -1.8717E-08 | -4.7674E-06 |
| 8 | -88.698 | -1.3676E-01 | -7.9805E-02 | 4.7886E-02 | -6.5377E-02 | 2.1077E-02 | 6.1853E-02 | -4.847E-02 |
| 9 | -1.4431 | -6.2851E-02 | -4.5333E-02 | 2.5667E-02 | 3.9365E-02 | -6.5484E-03 | 8.9017E-04 | -6.8644E-09 |
| 10 | -3.9422 | -6.3911E-02 | 1.1734E-02 | 1.0096E-01 | -5.4821E-02 | -3.6585E-03 | 4.9331E-03 | -5.2009E-04 |
| 11 | -0.80203 | 1.3759E-01 | -4.6276E-02 | 2.9419E-02 | 9.9451E-03 | -4.5324E-03 | -3.758E-03 | 1.2345E-03 |
| 12 | -23.892 | -1.5806E-01 | 9.3113E-02 | -6.5765E-02 | 3.8522E-02 | -1.2227E-02 | 1.9054E-03 | -1.1616E-04 |
| 13 | -8.5625 | -7.1602E-02 | 3.0643E-02 | -1.383E-02 | 4.4535E-03 | -9.056E-04 | 1.0206E-04 | -4.7674E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
