# Miniature camera lens, 4 elements, 5.379 mm, f/2.77

- lens: US8514503B2/example-5
- source: US8514503B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.379
- f_number: 2.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is
5.379 mm at f/2.77.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.089 | 1.223 | 1.51 / 55.94 | element 1, asphere |
| 2 | -7.354 | 0.121 | air | asphere |
| 3 | 25.493 | 0.517 | 1.614 / 25.3 | element 2, asphere |
| 4 | 4.605 | 1.078 | air | asphere |
| 5 | -7.254 | 1.1 | 1.51 / 55.94 | element 3, asphere |
| 6 | -1.258 | 0.12 | air | asphere |
| 7 | infinity | 0.83 | 1.51 / 55.94 | element 4, asphere |
| 8 | 1.243 | 0.761 | air | asphere |
| 9 | infinity | 0.3 | 1.516 / 64.14 |  |
| 10 | infinity | 0.757 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.19467213 | 1.04397042E-03 | -3.85458723E-03 | -5.66944802E-03 | 2.89066417E-04 | 2.97777043E-04 | 8.14431963E-04 | -2.37032542E-03 |
| 2 | -17.5608796 | -1.79589397E-02 | -1.35892457E-03 | -2.36939373E-02 | 1.62764254E-04 | 2.67603757E-03 | 1.05874807E-03 | -5.92070698E-04 |
| 3 | -17.1721793 | -2.03973254E-02 | -9.37019288E-03 | -2.3093583E-02 | 2.43423864E-02 | -2.42815006E-02 | -1.01633673E-02 | 3.15010331E-02 |
| 4 | -12.6608507 | 2.15466907E-02 | -6.61700763E-02 | 8.46452414E-02 | -3.886349E-02 | -1.93803363E-02 | 9.98467572E-03 | 9.76972942E-03 |
| 5 | 8.09542889 | 1.31471244E-02 | -1.27339083E-02 | -2.09778723E-03 | 1.00025048E-02 | -3.48579925E-03 | -1.72474871E-03 | 1.99967945E-03 |
| 6 | -5.63604545 | -9.7137158E-02 | 7.47003894E-03 | 1.62570846E-02 | -3.02121888E-03 | -8.00999138E-04 | 4.6869399E-04 | 6.04952626E-04 |
| 7 | -1 | -6.54392078E-02 | 3.30573155E-03 | -8.89241299E-03 | 2.16529564E-03 | 2.52326263E-03 | -3.0065376E-04 | -9.12013056E-05 |
| 8 | -6.49969716 | 1.40348227E-02 | -6.50951213E-02 | 3.13878778E-02 | -4.39667179E-03 | -1.30838204E-03 | 2.44001235E-04 | 1.08201814E-04 |

| surface | A10 |
|---|---|
| 1 | 6.53538824E-04 |
| 2 | 1.10173823E-03 |
| 3 | -1.08097223E-02 |
| 4 | -4.52591388E-03 |
| 5 | -8.65648964E-04 |
| 6 | -9.36867075E-05 |
| 7 | -2.26002462E-06 |
| 8 | -2.63826249E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.379 | mm | 0.0215 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
