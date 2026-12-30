# Miniature camera lens, 6 elements, 4.05 mm, f/2.15

- lens: US8743482B1/embodiment-1
- source: US8743482B1
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 2.15
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.05 mm at f/2.15, with a
half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.292 | air | stop |
| 2 | 1.517 | 0.546 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.235 | 0.19 | air | asphere |
| 4 | -2.698 | 0.235 | 1.64 / 23.3 | element 2, asphere |
| 5 | -8.562 | 0.214 | air | asphere |
| 6 | 2.872 | 0.423 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.706 | 0.305 | air | asphere |
| 8 | -6.522 | 0.483 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.27 | 0.278 | air | asphere |
| 10 | -1.197 | 0.265 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.536 | 0.238 | air | asphere |
| 12 | 2.515 | 0.844 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.352 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.021718 | -5.1913E-03 | 2.2215E-02 | -5.1482E-02 | -5.9448E-03 | 7.1311E-02 | -7.9772E-02 | 0 |
| 3 | 3 | -3.9825E-02 | 5.0353E-03 | -7.7262E-02 | -1.2204E-02 | 4.7188E-02 | -2.0493E-02 | 0 |
| 4 | -18.058 | -1.5116E-02 | 1.3457E-01 | -8.6758E-02 | -1.1515E-01 | 2.1814E-01 | -6.9782E-02 | 0 |
| 5 | -1 | 6.2549E-02 | 1.1708E-01 | 3.1985E-02 | -1.9542E-01 | 2.4263E-01 | -6.4119E-02 | 0 |
| 6 | 0.13131 | -1.8557E-01 | 4.2769E-02 | -6.8506E-04 | -1.0213E-01 | 4.3757E-02 | 1.0394E-03 | 0 |
| 7 | 3 | -1.2876E-01 | 6.6064E-03 | -4.338E-02 | -1.0349E-02 | 1.0811E-02 | -1.6154E-04 | 0 |
| 8 | 1.6742 | -1.2394E-01 | 1.8591E-03 | 9.0964E-03 | -4.7428E-02 | -1.9387E-02 | 9.0085E-02 | -3.9867E-02 |
| 9 | 0.81817 | -1.1767E-01 | 1.8986E-02 | 7.8339E-03 | 2.2227E-02 | -4.6067E-03 | -2.7538E-03 | 2.1404E-04 |
| 10 | -4.3944 | -7.1436E-02 | -1.338E-01 | 1.917E-01 | -5.6516E-02 | -1.2708E-02 | 4.5799E-03 | 4.0935E-04 |
| 11 | -0.59382 | 6.0491E-02 | -5.3842E-02 | 1.9686E-02 | 1.02E-02 | -2.5481E-03 | -2.4793E-03 | 7.0449E-04 |
| 12 | -30 | -1.7256E-01 | 7.2724E-02 | -4.185E-02 | 2.0935E-02 | -5.8621E-03 | 8.5267E-04 | -5.0967E-05 |
| 13 | -6.8342 | -6.4734E-02 | 2.5577E-02 | -9.1515E-03 | 2.3031E-03 | -3.8261E-04 | 3.5683E-05 | -1.3416E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
