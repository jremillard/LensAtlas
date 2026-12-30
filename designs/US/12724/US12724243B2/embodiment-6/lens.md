# Miniature camera lens, 7 elements, 8.41 mm, f/1.65

- lens: US12724243B2/embodiment-6
- source: US12724243B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 8.41
- f_number: 1.65
- half_field_deg: 42.375
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens and lens assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 8.41 mm at
f/1.65, with a half field of 42.375 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.121 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.375 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.216 | 1.231 | 1.4959 / 81.65 | element 1, asphere |
| 2 | 6.936 | 0.299 | air | asphere |
| 3 | 8.953 | 0.434 | 1.67 / 19.39 | element 2, asphere |
| 4 | 8.251 | 0.608 | air | asphere |
| 5 | 37.503 | 0.309 | 1.67 / 19.39 | element 3, asphere |
| 6 | 15.669 | 0.102 | air | asphere |
| 7 | 13.578 | 0.758 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -292.571 | 1.009 | air | asphere |
| 9 | -8.712 | 0.532 | 1.5661 / 37.71 | element 5, asphere |
| 10 | 22.099 | 0.058 | air | asphere |
| 11 | 2.381 | 0.778 | 1.5346 / 55.69 | element 6, asphere |
| 12 | 7.18 | 1.266 | air | asphere |
| 13 | 5.206 | 0.57 | 1.5346 / 55.69 | element 7, asphere |
| 14 | 2.371 | 1.039 | air | asphere |
| 15 | infinity | 0.31 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.597 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0083511 | 3.0416E-03 | -6.7559E-03 | 7.2193E-03 | -4.4401E-03 | 1.654E-03 | -3.7991E-04 | 5.2454E-05 |
| 2 | -2.2386 | -1.8325E-03 | -6.2056E-03 | 6.3455E-03 | -3.9221E-03 | 1.5284E-03 | -3.7463E-04 | 5.5844E-05 |
| 3 | 0.17272 | -6.3628E-03 | -4.3027E-03 | 5.2292E-03 | -2.9937E-03 | 1.1338E-03 | -2.6615E-04 | 3.6347E-05 |
| 4 | 0.085597 | -5.4747E-04 | -8.3907E-03 | 1.2964E-02 | -1.0518E-02 | 5.4717E-03 | -1.7916E-03 | 3.5836E-04 |
| 5 | 36.755 | -5.5259E-03 | 6.5691E-05 | -2.9663E-03 | 2.2339E-03 | -9.6245E-04 | 2.3482E-04 | -2.8007E-05 |
| 6 | -0.21039 | -1.6668E-03 | 9.196E-07 | -9.2854E-03 | 9.7427E-03 | -5.2528E-03 | 1.6659E-03 | -3.1139E-04 |
| 7 | 4.3121 | 3.4124E-03 | -1.1613E-02 | 4.8174E-03 | -6.1469E-04 | -3.4149E-04 | 1.9442E-04 | -4.3447E-05 |
| 8 | -432.31 | -8.6109E-04 | -2.6609E-03 | -5.6849E-04 | 8.5378E-04 | -3.5439E-04 | 7.8734E-05 | -9.822E-06 |
| 9 | -1.4475 | 2.5904E-02 | -1.1283E-02 | 6.6257E-04 | 2.331E-03 | -1.5321E-03 | 4.5933E-04 | -5.8154E-05 |
| 10 | -0.64014 | -3.2741E-02 | -5.3351E-04 | 6.5169E-03 | -3.6586E-03 | 1.1243E-03 | -2.2043E-04 | 2.8258E-05 |
| 11 | -6.1029 | 5.0011E-03 | -5.3393E-03 | 1.703E-03 | -5.254E-04 | 1.1499E-04 | -1.6379E-05 | 1.4757E-06 |
| 12 | -0.93995 | 3.1814E-02 | -1.3705E-02 | 2.9E-03 | -4.3374E-04 | 4.6372E-05 | -3.1841E-06 | 7.1361E-08 |
| 13 | -0.94649 | -5.9012E-02 | 1.0307E-02 | -1.2382E-03 | 8.8628E-05 | -3.5568E-07 | -6.5153E-07 | 7.4722E-08 |
| 14 | -0.99947 | -6.9118E-02 | 1.6454E-02 | -3.4015E-03 | 5.5547E-04 | -6.9006E-05 | 6.3898E-06 | -4.3583E-07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | -3.9931E-06 | 1.2843E-07 | 0 | 0 | 0 | 0 | 0 |
| 2 | -4.6149E-06 | 1.615E-07 | 0 | 0 | 0 | 0 | 0 |
| 3 | -2.5327E-06 | 6.4026E-08 | 0 | 0 | 0 | 0 | 0 |
| 4 | -4.0108E-05 | 1.9373E-06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 6.4581E-07 | 1.1424E-07 | 0 | 0 | 0 | 0 | 0 |
| 6 | 3.1725E-05 | -1.3534E-06 | 0 | 0 | 0 | 0 | 0 |
| 7 | 4.6733E-06 | -1.9785E-07 | 0 | 0 | 0 | 0 | 0 |
| 8 | 6.2615E-07 | -1.5136E-08 | 0 | 0 | 0 | 0 | 0 |
| 9 | -5.6955E-06 | 3.6198E-06 | -6.7957E-07 | 7.1389E-08 | -4.4638E-09 | 1.5564E-10 | -2.3377E-12 |
| 10 | -2.2849E-06 | 9.9742E-08 | -3.2828E-10 | -2.1154E-10 | 1.1263E-11 | -2.5144E-13 | 2.1035E-15 |
| 11 | -7.9847E-08 | 2.1953E-09 | -5.5245E-12 | -1.0888E-12 | 4.7541E-15 | 8.013E-16 | -1.3079E-17 |
| 12 | 1.1284E-08 | -1.4823E-09 | 9.2105E-11 | -3.4813E-12 | 8.151E-14 | -1.0932E-15 | 6.4497E-18 |
| 13 | -4.67E-09 | 1.8905E-10 | -5.1264E-12 | 9.1385E-14 | -9.9959E-16 | 5.6897E-18 | -1.0268E-20 |
| 14 | 2.1748E-08 | -7.8814E-10 | 2.046E-11 | -3.7028E-13 | 4.4347E-15 | -3.1589E-17 | 1.0135E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.41 | mm | 0.0336 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
