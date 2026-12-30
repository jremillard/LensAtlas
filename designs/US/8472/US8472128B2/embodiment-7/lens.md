# Miniature camera lens, 6 elements, 3.22 mm, f/2.8

- lens: US8472128B2/embodiment-7
- source: US8472128B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 2.8
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.22 mm at f/2.8, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.4465 | 0.666 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.13963 | -0.059 | air | asphere |
| 3 | infinity | 0.139 | air | stop |
| 4 | 2.51124 | 0.274 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.4055 | 0.127 | air | asphere |
| 6 | 1.74118 | 0.337 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.4796 | 0.523 | air | asphere |
| 8 | 9.632 | 0.253 | 1.65 / 21.4 | element 4, asphere |
| 9 | 4.892 | 0.135 | air | asphere |
| 10 | -4.1295 | 0.552 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.26285 | 0.157 | air | asphere |
| 12 | 2.12769 | 0.582 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.96539 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -12.1103 | -6.33181E-02 | -7.79705E-02 | 1.81985E-01 | -3.02099E-01 | 1.85885E-01 | -2.53315E-02 |
| 2 | -9.04234 | -8.71325E-02 | -9.19801E-02 | 1.91144E-01 | -1.17503E-01 | -8.08675E-02 | 9.99018E-03 |
| 4 | -17.9544 | 6.8566E-02 | -2.99086E-01 | 4.80566E-01 | -7.7976E-01 | 8.27201E-01 | -3.883E-01 |
| 5 | -3.7233 | -5.29481E-02 | -7.70329E-02 | -1.26853E-01 | 9.38084E-02 | -8.36767E-08 | 0 |
| 6 | -2.74597 | 8.06553E-03 | 3.36974E-02 | -8.52789E-02 | 8.39224E-02 | -8.50732E-08 | 0 |
| 7 | -6.97332 | -2.16351E-02 | 1.19401E-03 | 1.21889E-01 | -2.59456E-01 | 3.71524E-01 | -1.46766E-01 |
| 8 | -1 | -2.31628E-01 | -2.02638E-01 | 3.76184E-01 | -3.7112E-01 | 1.69579E-01 | -7.71625E-05 |
| 9 | -1 | -2.22188E-01 | -6.15335E-02 | 1.39469E-01 | -6.40355E-02 | 4.05419E-02 | -2.04804E-02 |
| 10 | 10.3801 | 8.0262E-02 | 5.45109E-02 | -2.14931E-01 | 2.97662E-01 | -1.76555E-01 | 3.86199E-02 |
| 11 | -5.19697 | -9.7886E-02 | 1.65875E-01 | -1.28327E-01 | 6.50203E-02 | -1.7009E-02 | 1.18927E-03 |
| 12 | -1 | -1.7338E-01 | -1.97329E-02 | 4.26406E-02 | -8.26664E-03 | -2.39561E-03 | 6.51329E-04 |
| 13 | -3.32043 | -1.22729E-01 | 4.35851E-02 | -1.24999E-02 | 2.68101E-03 | -4.26678E-04 | 2.36162E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
