# Miniature camera lens, 6 elements, 3.04 mm, f/2.36

- lens: US8743477B2/embodiment-5
- source: US8743477B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.36
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.04 mm at f/2.36, with a
half field of 37.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.827 | 0.306 | 1.585 / 60.2 | element 1, asphere |
| 2 | 1.627 | 0.091 | air | asphere |
| 3 | infinity | -0.008 | air | stop |
| 4 | 1.009 | 0.285 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.2 | 0.124 | air | asphere |
| 6 | 2.331 | 0.556 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.927 | 0.125 | air | asphere |
| 8 | -0.818 | 0.325 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.532 | 0.165 | air | asphere |
| 10 | -100 | 0.711 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.692 | 0.035 | air | asphere |
| 12 | -1.438 | 0.68 | 1.585 / 60.2 | element 6, asphere |
| 13 | 1.254 | 0.514 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.1744 | -6.2158E-02 | 2.8439E-01 | 1.2869E-01 | -2.8798E+00 | 6.1201E+00 | -4.4668E+00 |
| 2 | -12.936 | -3.7597E-01 | 1.7233E+00 | -3.3631E+00 | 8.5363E-01 | 2.124E+00 | -1.3402E+00 |
| 4 | -6.7519 | -3.0966E-01 | 1.3013E+00 | -3.4194E+00 | -1.2213E+00 | 1.6924E+01 | -2.4425E+01 |
| 5 | -5.0129 | -2.1361E-01 | 3.0886E-01 | -9.5428E-01 | 1.1113E+00 | -2.136E+00 | 1.4138E+00 |
| 6 | -2.1551 | -2.0676E-01 | 1.8109E-02 | -1.3617E-01 | -3.7572E-01 | 7.3357E-01 | -4.3708E-02 |
| 7 | -1.5639 | 5.3237E-03 | -3.4528E-01 | 8.2335E-02 | 4.3945E-02 | 2.3048E-01 | -9.0158E-02 |
| 8 | -1.29 | 6.2228E-01 | -1.3438E+00 | 2.2969E+00 | -2.6049E+00 | 1.8166E+00 | -6.283E-01 |
| 9 | -4.0561 | 2.5011E-01 | -4.0686E-01 | 6.8267E-01 | -6.7325E-01 | 3.3052E-01 | -5.6697E-02 |
| 10 | -3.8033 | -3.0161E-01 | 2.8162E-01 | -1.9705E-01 | 3.2174E-02 | 1.1505E-02 | -1.9889E-03 |
| 11 | -3.2996 | -7.9789E-02 | -1.7721E-02 | 2.26E-01 | -2.2372E-01 | 8.2432E-02 | -1.0459E-02 |
| 12 | -11.992 | -3.1058E-02 | 4.2113E-02 | -2.3969E-02 | 1.2799E-03 | 1.0673E-03 | -6.1624E-04 |
| 13 | -9.6254 | -6.5556E-02 | 2.526E-02 | -9.0337E-03 | 2.0805E-03 | -3.1568E-04 | 2.0071E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
