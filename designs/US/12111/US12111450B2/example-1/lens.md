# Miniature camera lens, 7 elements, 1.5 mm

- lens: US12111450B2/example-1
- source: US12111450B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
- f_number: not given
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.5 mm, with a half field of 65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/2 for drawings.
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.27 | 0.3348 | 1.546 / 56.09 | element 1, asphere |
| 2 | 0.7926 | 0.6918 | air | asphere |
| 3 | 2.794 | 0.3704 | 1.677 / 19.24 | element 2, asphere |
| 4 | 14.0643 | 0.1 | air | asphere |
| 5 | -3.0136 | 0.21 | 1.537 / 55.71 | element 3, asphere |
| 6 | 3.1867 | 0.1 | air | asphere |
| 7 | infinity | 0.01 | air | stop in the patent, stop |
| 8 | 2.4425 | 0.8947 | 1.546 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -0.8911 | 0.1 | air | 8 in the patent, asphere |
| 10 | -0.6751 | 0.17 | 1.677 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.3772 | 0.402 | air | 10 in the patent, asphere |
| 12 | 3.5076 | 1.0918 | 1.537 / 55.71 | 11 in the patent, element 6, asphere |
| 13 | -2.0065 | 1.571 | air | 12 in the patent, asphere |
| 14 | 2.074 | 0.17 | 1.537 / 55.71 | 13 in the patent, element 7, asphere |
| 15 | 4.1669 | 0.1 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.518 / 64.17 | 15 in the patent |
| 17 | infinity | 0.54 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.1103E-02 | 6.0294E-03 | -7.4745E-04 | -5.5857E-06 | -4.5038E-06 | -6.4369E-07 | 0 |
| 2 | -1 | 2.0149E-01 | 5.855E-02 | 2.3846E-02 | 1.2279E-02 | 6.5307E-03 | 3.8721E-03 | 2.3366E-03 |
| 3 | 0 | 4.2441E-02 | -1.0641E-03 | -1.7441E-04 | 1.0557E-03 | -1.5477E-04 | 4.5315E-06 | 4.7869E-06 |
| 4 | 0 | -2.9457E-03 | -2.3625E-03 | 6.7672E-04 | -1.3647E-04 | -1.9701E-05 | 2.7491E-08 | 6.7518E-06 |
| 5 | 0 | 4.764E-02 | -5.1925E-03 | 8.502E-04 | -6.2514E-04 | 4.3953E-04 | -2.1068E-04 | 4.248E-05 |
| 6 | 0 | 1.9897E-02 | 6.39E-04 | -4.5363E-04 | -4.1503E-04 | 1.0375E-04 | 7.5063E-05 | 5.8349E-07 |
| 8 | 0 | -3.295E-03 | 8.4301E-03 | -1.731E-03 | -5.9727E-04 | 2.8365E-04 | 7.295E-05 | -5.4818E-05 |
| 9 | 0 | -4.1304E-02 | -1.8428E-02 | -2.9775E-03 | -3.3795E-03 | -1.6268E-03 | -8.624E-04 | -4.6615E-04 |
| 10 | -1 | -8.3525E-03 | -3.4136E-02 | -6.0833E-04 | -7.4533E-04 | -1.6911E-04 | -1.2237E-04 | 2.0401E-05 |
| 11 | 0 | 2.4245E-01 | -3.4317E-02 | 7.0161E-03 | -8.647E-04 | -1.4008E-05 | 6.7311E-07 | 6.2125E-07 |
| 12 | 0 | -1.5637E-01 | 3.0078E-02 | -5.2156E-03 | 1.8225E-03 | -4.5564E-04 | 1.44E-04 | -2.1134E-05 |
| 13 | 0 | -5.0568E-02 | 3.2793E-02 | 2.2632E-03 | 1.0855E-03 | 1.3331E-04 | 2.2386E-05 | 7.2288E-06 |
| 14 | 0 | -1.8787E+00 | 1.2971E-01 | 4.7425E-03 | -9.7474E-03 | -1.9283E-03 | 1.2845E-03 | -3.7535E-04 |
| 15 | 0 | -1.1782E+00 | 1.7227E-01 | -5.0332E-03 | -5.6976E-03 | -7.9457E-06 | -1.7046E-07 | -1.5115E-08 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1.3957E-03 | 8.5965E-04 | 5.0116E-04 | 2.9685E-04 | 1.5298E-04 | 7.2815E-05 | 1.0347E-05 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -2.5402E-04 | -1.386E-04 | -7.5183E-05 | -4.0142E-05 | -2.0699E-05 | -1.0119E-05 | -3.792E-06 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Aspheric terms unclear:** the terms are copied as printed, but the lens is not sharp with them,
  and surface 13 would get a depth of many millimetres. The terms probably belong to heights divided
  by a radius for each surface that the patent does not print.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
