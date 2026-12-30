# Miniature camera lens, 6 elements, 3.9 mm

- lens: US10859796B2/embodiment-5
- source: US10859796B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4116 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6868 | 0.8116 | 1.62 / 64.1 | element 1, asphere |
| 2 | 5.461 | 0.0715 | air | asphere |
| 3 | 4.431 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.7243 | 0.3934 | air | asphere |
| 5 | 17.8475 | 0.4876 | 1.55 / 56.1 | element 3, asphere |
| 6 | 15.4836 | 0.3593 | air | asphere |
| 7 | -10.7896 | 0.5362 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.5675 | 0.03 | air | asphere |
| 9 | -14.3403 | 0.3503 | 1.65 / 23.5 | element 5, asphere |
| 10 | -15 | 0.0775 | air | asphere |
| 11 | 6.5003 | 0.3368 | 1.54 / 55.7 | element 6, asphere |
| 12 | 1.2435 | 0.5087 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.3371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.6251 | 6.0555E-02 | 5.8092E-03 | -3.948E-02 | 5.8671E-02 | -5.2338E-02 | 2.3803E-02 | -5.0346E-03 |
| 2 | -45.0757 | -1.1654E-01 | 1.245E-01 | 5.3256E-02 | -3.1606E-01 | 3.6955E-01 | -2.0285E-01 | 4.3708E-02 |
| 3 | -22.1321 | -1.7228E-01 | 2.8757E-01 | 8.3E-02 | -6.2173E-01 | 7.828E-01 | -4.3955E-01 | 9.3372E-02 |
| 4 | -15.9418 | 2.2603E-02 | 1.2581E-01 | 8.2631E-02 | -2.2266E-01 | 9.3248E-02 | 1.6527E-01 | -9.776E-02 |
| 5 | -63.9923 | -1.2894E-01 | 2.4952E-03 | -1.8943E-02 | 3.6619E-03 | 9.6905E-02 | -1.9447E-01 | 1.3534E-01 |
| 6 | -63.4554 | -8.4146E-02 | -3.5177E-02 | 7.2855E-03 | -3.4277E-02 | 6.4405E-02 | -4.5877E-02 | 1.5085E-02 |
| 7 | -42.166 | 3.338E-02 | -1.8211E-02 | 2.5208E-02 | -1.2361E-01 | 1.2591E-01 | -5.751E-02 | 1.034E-02 |
| 8 | -8.5973 | -6.8643E-02 | 1.4479E-01 | -1.8285E-01 | 1.219E-01 | -4.0771E-02 | 5.4992E-03 | -8.5891E-05 |
| 9 | -55.6184 | 8.7425E-02 | -1.5107E-01 | -2.9102E-02 | 9.8208E-02 | -4.981E-02 | 1.0762E-02 | -8.8214E-04 |
| 10 | 12.4275 | 1.9566E-01 | -3.4582E-01 | 2.1208E-01 | -7.0951E-02 | 1.4058E-02 | -1.5267E-03 | 6.826E-05 |
| 11 | -37.9492 | -1.7476E-01 | 1.3446E-02 | 4.2603E-02 | -2.0705E-02 | 4.3014E-03 | -4.2969E-04 | 1.6715E-05 |
| 12 | -6.817 | -1.7663E-01 | 1.074E-01 | -4.0417E-02 | 9.2473E-03 | -1.2904E-03 | 1.0147E-04 | -3.4208E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
