# Miniature camera lens, 6 elements, 3.86 mm

- lens: US10859796B2/embodiment-4
- source: US10859796B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.86 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.409 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.679 | 0.7766 | 1.62 / 60.4 | element 1, asphere |
| 2 | 6.1502 | 0.0708 | air | asphere |
| 3 | 4.8899 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.7026 | 0.3954 | air | asphere |
| 5 | 21.5515 | 0.508 | 1.55 / 56.1 | element 3, asphere |
| 6 | 21.3 | 0.3689 | air | asphere |
| 7 | -11.7111 | 0.513 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.7262 | 0.03 | air | asphere |
| 9 | -5158.9502 | 0.35 | 1.65 / 23.5 | element 5, asphere |
| 10 | 49.9869 | 0.0883 | air | asphere |
| 11 | 4.4473 | 0.3528 | 1.54 / 55.7 | element 6, asphere |
| 12 | 1.2479 | 0.5091 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.3371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.6236 | 6.123E-02 | 9.6914E-03 | -5.1005E-02 | 7.8296E-02 | -7.1415E-02 | 3.3084E-02 | -6.9589E-03 |
| 2 | -45.4431 | -1.2414E-01 | 1.644E-01 | -3.9313E-02 | -1.9603E-01 | 2.7475E-01 | -1.5843E-01 | 3.4275E-02 |
| 3 | -24.007 | -1.8033E-01 | 3.5444E-01 | -1.2398E-01 | -3.0374E-01 | 4.9972E-01 | -2.9791E-01 | 6.3553E-02 |
| 4 | -15.8181 | 2.1451E-02 | 1.5404E-01 | -1.5537E-02 | -1.1853E-01 | 1.0508E-01 | 5.1356E-02 | -2.8879E-02 |
| 5 | -20.587 | -1.2527E-01 | -9.9046E-04 | 7.5964E-03 | -1.0241E-01 | 2.889E-01 | -3.6913E-01 | 1.9943E-01 |
| 6 | -61.747 | -8.5292E-02 | -3.2348E-02 | 8.2299E-03 | -4.9017E-02 | 8.9898E-02 | -6.4413E-02 | 1.9961E-02 |
| 7 | -69.4168 | 2.6421E-02 | 1.9031E-02 | -5.9176E-02 | -8.5956E-03 | 3.639E-02 | -2.1129E-02 | 4.3941E-03 |
| 8 | -9.7152 | -6.4075E-02 | 1.3629E-01 | -1.5878E-01 | 9.8196E-02 | -3.1266E-02 | 4.2273E-03 | -1.0927E-04 |
| 9 | -80 | 9.8044E-02 | -1.8956E-01 | 3.7191E-02 | 4.3633E-02 | -2.6347E-02 | 5.6607E-03 | -4.4081E-04 |
| 10 | 70.635 | 1.8839E-01 | -3.4407E-01 | 2.1472E-01 | -7.4134E-02 | 1.5413E-02 | -1.7953E-03 | 8.9108E-05 |
| 11 | -35.9696 | -1.7275E-01 | 1.0926E-02 | 4.5365E-02 | -2.2304E-02 | 4.7859E-03 | -5.0298E-04 | 2.1086E-05 |
| 12 | -6.1878 | -1.8744E-01 | 1.1148E-01 | -3.9727E-02 | 8.4697E-03 | -1.074E-03 | 7.4205E-05 | -2.1123E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
