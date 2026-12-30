# Miniature camera lens, 6 elements, 3.95 mm, f/2.1

- lens: US8724237B2/embodiment-7
- source: US8724237B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.1
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.95 mm at f/2.1, with a
half field of 38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.238 | 0.37 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.562 | 0.049 | air | asphere |
| 3 | infinity | 0.067 | air | stop |
| 4 | 2.35 | 0.572 | 1.544 / 55.9 | element 2, asphere |
| 5 | -8.608 | 0.07 | air | asphere |
| 6 | -14.356 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 7 | 4.276 | 0.251 | air | asphere |
| 8 | 3.994 | 0.314 | 1.544 / 55.9 | element 4, asphere |
| 9 | 12.162 | 0.419 | air | asphere |
| 10 | -1.642 | 0.605 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.024 | 0.03 | air | asphere |
| 12 | 4.037 | 0.895 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.212 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -17.054 | -2.2088E-03 | -2.3817E-02 | 1.0219E-02 | -1.3798E-02 | 1.7587E-02 | -4.0642E-03 | 0 |
| 2 | -18.294 | -1.9983E-01 | 8.6135E-02 | 4.6894E-02 | -6.6806E-02 | 3.6969E-02 | -2.3032E-03 | 0 |
| 4 | -7.9066 | -1.3805E-01 | -2.926E-02 | 1.2893E-01 | -7.1088E-02 | 6.6247E-03 | -4.1008E-03 | 0 |
| 5 | -5.9188 | -2.8009E-02 | -2.6379E-01 | 4.021E-01 | -3.4785E-01 | 1.5665E-01 | -3.2267E-02 | 0 |
| 6 | -20.25 | 9.7257E-03 | -9.2986E-02 | 1.2734E-01 | -1.284E-01 | 5.1676E-02 | -2.6464E-03 | 0 |
| 7 | -0.045433 | -7.3842E-02 | 1.5072E-01 | -2.2907E-01 | 1.7637E-01 | -8.2065E-02 | 1.9308E-02 | 0 |
| 8 | -4.57 | -1.4729E-01 | 2.4249E-02 | -3.0233E-02 | -1.6827E-02 | 4.572E-02 | -1.3337E-02 | 0 |
| 9 | -23.344 | -4.6316E-02 | -5.1526E-02 | 2.9264E-02 | -2.1802E-02 | 2.0292E-02 | -5.0774E-03 | 6.5294E-05 |
| 10 | -6.2336 | -5.0481E-03 | -3.04E-02 | -9.2804E-03 | 4.4876E-02 | -2.6661E-02 | 6.0873E-03 | -4.5345E-04 |
| 11 | -3.2158 | -9.7741E-02 | 3.4843E-02 | -3.4944E-02 | 3.7611E-02 | -1.662E-02 | 3.9778E-03 | -4.0517E-04 |
| 12 | -1 | -1.036E-01 | -4.882E-02 | 8.14E-02 | -5.1963E-02 | 1.7976E-02 | -3.4245E-03 | 2.7816E-04 |
| 13 | -5.6887 | -5.7045E-02 | 1.5594E-02 | -3.227E-03 | 2.9972E-04 | 2.0989E-06 | -3.0472E-06 | 1.8496E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
