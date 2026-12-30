# Miniature camera lens, 7 elements, 5.444 mm, f/1.68

- lens: US12631854B2/table-1
- source: US12631854B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.444
- f_number: 1.68
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 7 elements and 14 aspheric surfaces. The focal length is 5.444 mm at f/1.68.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.954 | 0.901 | 1.4959 / 81.65 | element 1, asphere |
| 2 | 6.502 | 0.198 | air | asphere |
| 3 | 39.715 | 0.25 | 1.67 / 19.39 | element 2, asphere |
| 4 | 11.877 | 0.386 | air | asphere |
| 5 | 30.65 | 0.2 | 2.1552 / 17.66 | element 3, asphere |
| 6 | 26.922 | 0.282 | air | asphere |
| 7 | -56.332 | 0.34 | 1.4959 / 81.65 | element 4, asphere |
| 8 | 88.254 | 0.388 | air | asphere |
| 9 | 7.908 | 0.399 | 1.5584 / 54.16 | element 5, asphere |
| 10 | 12.302 | 0.324 | air | asphere |
| 11 | 1.843 | 0.313 | 1.5168 / 64.17 | element 6, asphere |
| 12 | 3.135 | 1.016 | air | asphere |
| 13 | -2.051 | 0.37 | 1.5168 / 64.17 | element 7, asphere |
| 14 | -186.366 | 0.3 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.0284 | 1.6304E-02 | 5.5506E-03 | -7.3134E-03 | 1.4222E-02 | -1.6473E-02 |
| 2 | -61.59 | 2.5316E-02 | -4.1815E-02 | 9.0272E-02 | -1.4693E-01 | 1.5155E-01 |
| 3 | 89.986 | 6.2715E-03 | 4.7858E-04 | 1.8724E-02 | -1.9978E-02 | 9.7308E-03 |
| 4 | 71.942 | 1.4775E-02 | -8.4898E-03 | 4.4196E-02 | -5.8506E-02 | 5.6291E-02 |
| 5 | -300 | -4.4778E-02 | 2.3271E-02 | -1.2853E-01 | 3.14E-01 | -4.5558E-01 |
| 6 | -690.34 | -4.1448E-02 | 1.5105E-02 | -6.3376E-02 | 1.1531E-01 | -1.2219E-01 |
| 7 | -1200 | -5.6569E-02 | 5.5875E-02 | -1.5925E-01 | 2.5519E-01 | -2.4516E-01 |
| 8 | -399.5 | -6.1878E-02 | 5.1837E-02 | -1.15E-01 | 1.4324E-01 | -1.0603E-01 |
| 9 | -3.5609 | -4.3182E-02 | 2.3792E-02 | -1.1395E-02 | -2.0909E-03 | 3.8982E-03 |
| 10 | 4.6302 | -1.172E-01 | 8.1799E-02 | -4.4086E-02 | 1.6644E-02 | -4.8942E-03 |
| 11 | -1.8848 | -3.6585E-02 | -8.631E-03 | -2.2016E-03 | 8.4531E-04 | 1.2975E-04 |
| 12 | -5.5634 | 6.9052E-02 | -6.8781E-02 | 2.3397E-02 | -4.9168E-03 | 7.313E-04 |
| 13 | -3.0746 | -4.1396E-02 | 1.9396E-02 | -4.4949E-03 | 7.7235E-04 | -1.0015E-04 |
| 14 | -274.93 | -3.4593E-02 | 1.5122E-02 | -5.175E-03 | 1.1378E-03 | -1.5928E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.444 | mm | 0.0218 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
