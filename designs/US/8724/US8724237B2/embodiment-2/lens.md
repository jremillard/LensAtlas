# Miniature camera lens, 6 elements, 3.82 mm, f/2.08

- lens: US8724237B2/embodiment-2
- source: US8724237B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.08
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.82 mm at f/2.08, with a
half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 1.925 | 0.389 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.485 | 0.093 | air | asphere |
| 4 | 4.947 | 0.456 | 1.535 / 56.3 | element 2, asphere |
| 5 | -5.252 | 0.05 | air | asphere |
| 6 | 6 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.053 | 0.36 | air | asphere |
| 8 | 2.362 | 0.301 | 1.64 / 23.3 | element 4, asphere |
| 9 | 2.485 | 0.444 | air | asphere |
| 10 | -5.322 | 0.743 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.853 | 0.175 | air | asphere |
| 12 | -6.833 | 0.405 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.002 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.579 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0174 | -1.7602E-02 | -4.1251E-02 | 8.3898E-02 | -1.9571E-01 | 1.7598E-01 | -6.0291E-02 | 0 |
| 3 | -21.284 | -1.0497E-01 | -4.3461E-02 | 3.384E-02 | 1.7413E-01 | -1.558E-01 | 2.6001E-02 | 0 |
| 4 | -46.314 | -1.2414E-01 | -5.607E-02 | 2.0493E-01 | 5.6039E-02 | -1.4936E-01 | 3.1744E-02 | 0 |
| 5 | -54.375 | -7.7413E-03 | -3.1641E-01 | 7.1063E-01 | -8.0904E-01 | 4.7997E-01 | -1.2389E-01 | 0 |
| 6 | -24.903 | 5.6321E-02 | -2.3412E-01 | 2.8028E-01 | -2.5523E-01 | 1.6084E-01 | -4.1813E-02 | 0 |
| 7 | 0.87863 | -9.1202E-02 | 1.4683E-01 | -3.6827E-01 | 4.4797E-01 | -2.6309E-01 | 6.5169E-02 | 0 |
| 8 | -5.0989 | -1.4425E-01 | 5.7586E-02 | 2.795E-02 | -8.2107E-02 | 5.7236E-02 | -1.4877E-02 | 0 |
| 9 | -15.503 | -4.9393E-02 | -7.2288E-02 | 1.1088E-01 | -8.938E-02 | 3.7784E-02 | -6.6243E-03 | 2.8586E-04 |
| 10 | -24.383 | -3.2627E-02 | -3.5754E-02 | -5.2792E-02 | 1.1025E-01 | -6.7816E-02 | 1.9276E-02 | -2.1403E-03 |
| 11 | -3.8078 | -6.2222E-02 | -3.1991E-03 | -6.0694E-02 | 9.9926E-02 | -5.1849E-02 | 1.1715E-02 | -9.947E-04 |
| 12 | 9.7893 | 4.2056E-02 | -2.6711E-01 | 3.0325E-01 | -1.6401E-01 | 4.7313E-02 | -6.9887E-03 | 4.1724E-04 |
| 13 | -6.5718 | -9.7759E-02 | 3.5159E-02 | -6.7687E-03 | 3.1772E-04 | 5.6758E-05 | -7.0638E-06 | 2.2104E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
