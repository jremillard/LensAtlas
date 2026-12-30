# Camera lens, 9 elements, 5.45 mm, f/1.9

- lens: US11947189B2/embodiment-1
- source: US11947189B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 1.9
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
9 elements and 18 aspheric surfaces. The focal length is 5.45 mm at f/1.9, with a half field of 38.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.275 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.988 | 0.32 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 2.218 | 0.1 | air | asphere |
| 3 | 1.755 | 0.559 | 1.5444 / 55.82 | element 2, asphere |
| 4 | 6.431 | 0.139 | air | asphere |
| 5 | 5.144 | 0.462 | 1.64 / 23.54 | element 3, asphere |
| 6 | 2.785 | 0.18 | air | asphere |
| 7 | 5.688 | 0.608 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -52.817 | 0.313 | air | asphere |
| 9 | 32.614 | 0.376 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -239.598 | 0.125 | air | asphere |
| 11 | 4.347 | 0.316 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 4.527 | 0.292 | air | asphere |
| 13 | -3.311 | 0.22 | 1.64 / 23.54 | element 7, asphere |
| 14 | -3.907 | 0.043 | air | asphere |
| 15 | 2.725 | 0.935 | 1.5444 / 55.82 | element 8, asphere |
| 16 | 5.396 | 0.769 | air | asphere |
| 17 | 9.992 | 0.533 | 1.5346 / 55.69 | element 9, asphere |
| 18 | 2.413 | 0.602 | air | asphere |
| 19 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 20 | infinity | 0.215 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.89492 | -1.0336E-02 | 6.7712E-03 | 3.4489E-03 | -1.9053E-03 | 5.6056E-04 | -2.8576E-05 | -1.4365E-06 |
| 2 | -7.7549 | -3.1036E-02 | 1.3619E-02 | 6.1523E-03 | -3.7439E-04 | -6.014E-04 | -1.0757E-04 | 1.5472E-04 |
| 3 | -3.009 | -2.8042E-02 | 1.2215E-02 | -2.0023E-03 | -6.8632E-04 | 1.0066E-04 | 1.0064E-04 | -5.8587E-05 |
| 4 | -27.927 | -3.3909E-02 | 3.9339E-02 | -3.3192E-02 | 1.0851E-02 | -1.1012E-03 | 8.1669E-05 | -6.9287E-05 |
| 5 | -93.154 | -5.4817E-02 | 5.1855E-02 | -2.991E-02 | 8.6177E-03 | -1.6744E-03 | 6.5567E-04 | -1.3037E-04 |
| 6 | -27.408 | 6.5146E-03 | -1.2902E-02 | 2.4422E-02 | -1.6546E-02 | 4.1107E-03 | 5.7544E-05 | -1.1067E-04 |
| 7 | -78.483 | -8.4888E-03 | -1.6516E-03 | 8.0585E-03 | -3.8907E-03 | -1.6359E-04 | 6.0788E-04 | -1.1469E-04 |
| 8 | 939.43 | -1.7501E-02 | 4.6735E-03 | -6.9947E-03 | 1.5586E-03 | 2.4621E-04 | -1.6504E-04 | 2.1783E-05 |
| 9 | 360.21 | -6.3675E-03 | -4.9996E-05 | 6.3284E-04 | -1.7796E-03 | -3.1546E-05 | 1.7636E-04 | -3.6118E-05 |
| 10 | 999.99 | -3.8952E-02 | 6.0055E-03 | -7.1787E-04 | -3.6441E-04 | -4.7899E-05 | 2.2676E-05 | 6.0257E-06 |
| 11 | -108.92 | -7.0833E-03 | -1.7614E-02 | 1.9972E-05 | 5.2914E-04 | 1.1565E-05 | 3.3925E-05 | -5.4554E-06 |
| 12 | -141.93 | -4.116E-02 | 1.5623E-02 | -8.1902E-03 | -3.1623E-03 | 3.6437E-03 | -1.0476E-03 | 1.0336E-04 |
| 13 | 0.38785 | -2.528E-03 | 3.0351E-02 | -2.4777E-02 | 1.0352E-02 | -1.9966E-03 | 1.3206E-04 | 2.013E-06 |
| 14 | -15.779 | -3.3054E-02 | 3.1539E-02 | -1.7682E-02 | 5.7727E-03 | -9.1728E-04 | 5.9724E-05 | -7.2411E-07 |
| 15 | -10.649 | -2.4995E-02 | 8.1905E-03 | -5.5249E-03 | 1.3283E-03 | -2.0052E-04 | 1.5779E-05 | 1.9718E-07 |
| 16 | -11.43 | -1.1262E-02 | 3.1582E-03 | -1.4953E-03 | 2.8058E-04 | -2.1129E-05 | 3.9805E-07 | 1.2167E-08 |
| 17 | 2.3294 | -9.7875E-02 | 2.454E-02 | -3.465E-03 | 3.5165E-04 | -2.6144E-05 | 1.2117E-06 | -2.482E-08 |
| 18 | -3.5627 | -7.1352E-02 | 2.0952E-02 | -4.3785E-03 | 5.9338E-04 | -4.8332E-05 | 2.1255E-06 | -3.8505E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
