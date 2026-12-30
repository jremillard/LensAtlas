# Miniature camera lens, 7 elements, 8.35 mm, f/1.65

- lens: US12724243B2/embodiment-3
- source: US12724243B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 8.35
- f_number: 1.65
- half_field_deg: 42.265
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens and lens assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 8.35 mm at
f/1.65, with a half field of 42.265 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.097 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.265 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.429 | 1.375 | 1.4959 / 81.65 | element 1, asphere |
| 2 | 9.772 | 0.336 | air | asphere |
| 3 | 9.458 | 0.349 | 1.67 / 19.39 | element 2, asphere |
| 4 | 7.534 | 0.559 | air | asphere |
| 5 | 53.281 | 0.319 | 1.67 / 19.39 | element 3, asphere |
| 6 | 17.362 | 0.08 | air | asphere |
| 7 | 16.845 | 0.777 | 1.5444 / 55.82 | element 4, asphere |
| 8 | 1504.268 | 0.876 | air | asphere |
| 9 | -7.846 | 0.36 | 1.5661 / 37.71 | element 5, asphere |
| 10 | 20.107 | 0.094 | air | asphere |
| 11 | 2.23 | 0.874 | 1.5346 / 55.69 | element 6, asphere |
| 12 | 7.237 | 1.138 | air | asphere |
| 13 | 4.495 | 0.665 | 1.5346 / 55.69 | element 7, asphere |
| 14 | 2.378 | 1.183 | air | asphere |
| 15 | infinity | 0.31 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.738 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0087358 | 3.0265E-03 | -6.7264E-03 | 7.2001E-03 | -4.44E-03 | 1.6548E-03 | -3.7992E-04 | 5.2451E-05 |
| 2 | -0.35044 | -7.0781E-04 | -6.1905E-03 | 6.3366E-03 | -3.9217E-03 | 1.5283E-03 | -3.7464E-04 | 5.5842E-05 |
| 3 | 0.20151 | -5.3427E-03 | -4.1666E-03 | 5.1864E-03 | -2.9984E-03 | 1.1333E-03 | -2.6616E-04 | 3.6346E-05 |
| 4 | -0.79811 | -1.3707E-03 | -8.5815E-03 | 1.294E-02 | -1.0518E-02 | 5.4692E-03 | -1.7918E-03 | 3.5837E-04 |
| 5 | 2.2353 | -5.3456E-03 | -4.9989E-05 | -2.9546E-03 | 2.2446E-03 | -9.6352E-04 | 2.3429E-04 | -2.7928E-05 |
| 6 | -0.23029 | -1.4267E-03 | 7.0364E-05 | -9.2901E-03 | 9.7439E-03 | -5.2527E-03 | 1.6657E-03 | -3.114E-04 |
| 7 | -2.3718 | 2.3837E-03 | -1.1283E-02 | 4.7045E-03 | -6.0657E-04 | -3.3866E-04 | 1.9405E-04 | -4.3553E-05 |
| 8 | 1000 | -1.0307E-03 | -2.9147E-03 | -5.3336E-04 | 8.5342E-04 | -3.5476E-04 | 7.879E-05 | -9.8296E-06 |
| 9 | -6.9487 | 2.7107E-02 | -1.1375E-02 | 6.457E-04 | 2.3321E-03 | -1.5321E-03 | 4.5932E-04 | -5.8156E-05 |
| 10 | -2.5424 | -3.3092E-02 | -4.9444E-04 | 6.5171E-03 | -3.6587E-03 | 1.1243E-03 | -2.2043E-04 | 2.8258E-05 |
| 11 | -5.34 | 5.2024E-04 | -5.345E-03 | 1.7033E-03 | -5.2521E-04 | 1.15E-04 | -1.6379E-05 | 1.4757E-06 |
| 12 | -0.56901 | 3.201E-02 | -1.3718E-02 | 2.8998E-03 | -4.3372E-04 | 4.6373E-05 | -3.1841E-06 | 7.1362E-08 |
| 13 | -1.0078 | -5.9079E-02 | 1.0294E-02 | -1.2382E-03 | 8.8635E-05 | -3.5567E-07 | -6.5153E-07 | 7.4722E-08 |
| 14 | -0.99412 | -6.91E-02 | 1.6451E-02 | -3.4017E-03 | 5.5547E-04 | -6.9006E-05 | 6.3898E-06 | -4.3583E-07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | -3.9935E-06 | 1.2875E-07 | 0 | 0 | 0 | 0 | 0 |
| 2 | -4.6137E-06 | 1.6179E-07 | 0 | 0 | 0 | 0 | 0 |
| 3 | -2.5276E-06 | 6.4045E-08 | 0 | 0 | 0 | 0 | 0 |
| 4 | -4.0109E-05 | 1.9342E-06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 6.8362E-07 | 1.0463E-07 | 0 | 0 | 0 | 0 | 0 |
| 6 | 3.1727E-05 | -1.3541E-06 | 0 | 0 | 0 | 0 | 0 |
| 7 | 4.6726E-06 | -1.9594E-07 | 0 | 0 | 0 | 0 | 0 |
| 8 | 6.2566E-07 | -1.5008E-08 | 0 | 0 | 0 | 0 | 0 |
| 9 | -5.6955E-06 | 3.6198E-06 | -6.7957E-07 | 7.139E-08 | -4.4638E-09 | 1.5564E-10 | -2.3375E-12 |
| 10 | -2.2849E-06 | 9.9743E-08 | -3.2831E-10 | -2.1154E-10 | 1.1263E-11 | -2.5149E-13 | 2.102E-15 |
| 11 | -7.9845E-08 | 2.1953E-09 | -5.5237E-12 | -1.0886E-12 | 4.7393E-15 | 8.0029E-16 | -1.322E-17 |
| 12 | 1.1284E-08 | -1.4823E-09 | 9.2105E-11 | -3.4813E-12 | 8.151E-14 | -1.0932E-15 | 6.4502E-18 |
| 13 | -4.67E-09 | 1.8905E-10 | -5.1264E-12 | 9.1385E-14 | -9.996E-16 | 5.6897E-18 | -1.0268E-20 |
| 14 | 2.1748E-08 | -7.8814E-10 | 2.046E-11 | -3.7028E-13 | 4.4347E-15 | -3.1589E-17 | 1.0135E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.35 | mm | 0.0334 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
