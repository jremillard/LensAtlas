# Miniature camera lens, 7 elements, 8.48 mm, f/1.65

- lens: US12724243B2/embodiment-2
- source: US12724243B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 8.48
- f_number: 1.65
- half_field_deg: 41.925
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens and lens assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 8.48 mm at
f/1.65, with a half field of 41.925 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.094 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.925 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.418 | 1.337 | 1.4959 / 81.65 | element 1, asphere |
| 2 | 10.108 | 0.348 | air | asphere |
| 3 | 10.009 | 0.356 | 1.67 / 19.39 | element 2, asphere |
| 4 | 7.854 | 0.573 | air | asphere |
| 5 | 33.054 | 0.323 | 1.67 / 19.39 | element 3, asphere |
| 6 | 15.446 | 0.102 | air | asphere |
| 7 | 18.143 | 0.862 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -79.755 | 0.906 | air | asphere |
| 9 | -9.176 | 0.577 | 1.5661 / 37.71 | element 5, asphere |
| 10 | 26.595 | 0.084 | air | asphere |
| 11 | 2.377 | 0.726 | 1.5346 / 55.69 | element 6, asphere |
| 12 | 6.84 | 1.292 | air | asphere |
| 13 | 5.253 | 0.565 | 1.5346 / 55.69 | element 7, asphere |
| 14 | 2.361 | 1.086 | air | asphere |
| 15 | infinity | 0.31 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.613 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0025189 | 3.0441E-03 | -6.7299E-03 | 7.1984E-03 | -4.4396E-03 | 1.6547E-03 | -3.7992E-04 | 5.2451E-05 |
| 2 | -0.36017 | -8.0092E-04 | -6.1865E-03 | 6.3392E-03 | -3.9214E-03 | 1.5283E-03 | -3.7466E-04 | 5.5842E-05 |
| 3 | -0.69085 | -5.4894E-03 | -4.1771E-03 | 5.193E-03 | -2.9982E-03 | 1.1336E-03 | -2.6611E-04 | 3.6356E-05 |
| 4 | 0.24366 | -1.2591E-03 | -8.6736E-03 | 1.2941E-02 | -1.0518E-02 | 5.4696E-03 | -1.7915E-03 | 3.584E-04 |
| 5 | 32.673 | -5.2884E-03 | -5.0198E-05 | -2.9539E-03 | 2.2438E-03 | -9.6409E-04 | 2.3414E-04 | -2.7935E-05 |
| 6 | 0.65516 | -1.8054E-03 | 5.3518E-05 | -9.2955E-03 | 9.7421E-03 | -5.2524E-03 | 1.6657E-03 | -3.1139E-04 |
| 7 | -2.1569 | 2.7037E-03 | -1.1309E-02 | 4.7032E-03 | -6.0631E-04 | -3.3876E-04 | 1.9409E-04 | -4.3537E-05 |
| 8 | -951.23 | -8.5231E-04 | -2.9162E-03 | -5.3899E-04 | 8.513E-04 | -3.5485E-04 | 7.8803E-05 | -9.8245E-06 |
| 9 | 1.5722 | 2.5493E-02 | -1.1299E-02 | 6.5556E-04 | 2.3315E-03 | -1.5322E-03 | 4.5932E-04 | -5.8156E-05 |
| 10 | 4.3027 | -3.2963E-02 | -4.8294E-04 | 6.5174E-03 | -3.6587E-03 | 1.1243E-03 | -2.2043E-04 | 2.8258E-05 |
| 11 | -5.8077 | 5.223E-03 | -5.3369E-03 | 1.7033E-03 | -5.2521E-04 | 1.15E-04 | -1.638E-05 | 1.4757E-06 |
| 12 | -1.4406 | 3.1733E-02 | -1.3713E-02 | 2.8997E-03 | -4.3372E-04 | 4.6373E-05 | -3.1841E-06 | 7.1361E-08 |
| 13 | -1.0009 | -5.9099E-02 | 1.0294E-02 | -1.2381E-03 | 8.8635E-05 | -3.5569E-07 | -6.5153E-07 | 7.4722E-08 |
| 14 | -0.99048 | -6.9317E-02 | 1.645E-02 | -3.4017E-03 | 5.5547E-04 | -6.9006E-05 | 6.3898E-06 | -4.3583E-07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | -3.9933E-06 | 1.2865E-07 | 0 | 0 | 0 | 0 | 0 |
| 2 | -4.6143E-06 | 1.6173E-07 | 0 | 0 | 0 | 0 | 0 |
| 3 | -2.5301E-06 | 6.3371E-08 | 0 | 0 | 0 | 0 | 0 |
| 4 | -4.0107E-05 | 1.9331E-06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 6.9201E-07 | 1.0494E-07 | 0 | 0 | 0 | 0 | 0 |
| 6 | 3.1726E-05 | -1.3543E-06 | 0 | 0 | 0 | 0 | 0 |
| 7 | 4.6713E-06 | -1.9516E-07 | 0 | 0 | 0 | 0 | 0 |
| 8 | 6.2678E-07 | -1.5132E-08 | 0 | 0 | 0 | 0 | 0 |
| 9 | -5.6955E-06 | 3.6198E-06 | -6.7957E-07 | 7.139E-08 | -4.4638E-09 | 1.5564E-10 | -2.3375E-12 |
| 10 | -2.2849E-06 | 9.9742E-08 | -3.2826E-10 | -2.1154E-10 | 1.1263E-11 | -2.5145E-13 | 2.1043E-15 |
| 11 | -7.9845E-08 | 2.1953E-09 | -5.5245E-12 | -1.0887E-12 | 4.7391E-15 | 7.9997E-16 | -1.3226E-17 |
| 12 | 1.1284E-08 | -1.4823E-09 | 9.2105E-11 | -3.4813E-12 | 8.151E-14 | -1.0932E-15 | 6.4504E-18 |
| 13 | -4.67E-09 | 1.8905E-10 | -5.1264E-12 | 9.1385E-14 | -9.996E-16 | 5.6897E-18 | -1.0268E-20 |
| 14 | 2.1748E-08 | -7.8814E-10 | 2.046E-11 | -3.7028E-13 | 4.4347E-15 | -3.1589E-17 | 1.0135E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.48 | mm | 0.0339 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
