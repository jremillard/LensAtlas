# Zoom lens, 17 elements, 40.8 to 147 mm, f/2.88

- lens: US9563106B2/example-1
- source: US9563106B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40.8 to 147
- f_number: 2.88
- half_field_deg: 14.895 to 4.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Teleconverter mounted on a master lens apparatus
to obtain a lens system having a focal length longer than that of the master lens apparatus, and
imaging system comprising the same". It has 17 elements and 4 aspheric surfaces. The focal length is
40.8 to 147 mm at f/2.88, with a half field of 14.89 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d27 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.8 | 2.88 | 14.895 | 1.5 | 25.417 | 1.5 | 3.4776 | 13.4987 |
| 2 | 147 | 2.88 | 4.14 | 41.2615 | 1.5 | 3.517 | 32.9593 | 10.112 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.4432 | 2.4 | 1.85026 / 32.27 | element 1 |
| 2 | 73.5728 | 8.379 | 1.497 / 81.54 | element 2 |
| 3 | -383.7411 | 0.15 | air |  |
| 4 | 94.5553 | 4.286 | 1.603 / 65.44 | element 3 |
| 5 | 289.6284 | d5 | air |  |
| 6 | 93.6811 | 2 | 1.83481 / 42.71 | element 4 |
| 7 | 27.3524 | 5.724 | air |  |
| 8 | -61.7968 | 1.8 | 1.48749 / 70.23 | element 5 |
| 9 | 30.7192 | 5.169 | 1.84666 / 23.78 | element 6 |
| 10 | 738.277 | 3.915 | air |  |
| 11 | -38.1621 | 2 | 1.762 / 40.1 | element 7 |
| 12 | -154.2096 | d12 | air |  |
| 13 | 40.1727 | 6.046 | 1.804 / 46.57 | element 8 |
| 14 | -257.1582 | 0.15 | air |  |
| 15 | 26.7593 | 8.42 | 1.43875 / 94.93 | element 9 |
| 16 | -113.3976 | 0.569 | air |  |
| 17 | -102 | 1.8 | 1.90366 / 31.32 | element 10 |
| 18 | 33.827 | 4.447 | air |  |
| 19 | infinity | 1.5 | air |  |
| 20 | 53.0521 | 2.282 | 1.7432 / 49.34 | element 11, asphere |
| 21 | 113.0112 | 0.15 | air | asphere |
| 22 | 28.9682 | 4.305 | 1.64 / 60.08 | element 12 |
| 23 | 149.0277 | 0.15 | air |  |
| 24 | 44.8443 | 1.6 | 1.90366 / 31.32 | element 13 |
| 25 | 20.3711 | 5.252 | air |  |
| 26 | 27.3174 | 6.191 | 1.72916 / 54.68 | element 14 |
| 27 | -76.1282 | d27 | air |  |
| 28 | -2331.1195 | 1.2 | 1.8061 / 40.88 | element 15, asphere |
| 29 | 22.9849 | d29 | air | asphere |
| 30 | -139.576 | 1.6 | 1.51633 / 64.14 | element 16 |
| 31 | 45.7459 | 2.294 | air |  |
| 32 | 56.5885 | 4.072 | 1.90366 / 31.32 | element 17 |
| 33 | -75.5666 | d33 | air |  |
| 34 | infinity | 15.2 | air |  |
| 35 | infinity | 4 | 1.51633 / 64.14 |  |
| 36 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -1.1681E-05 | -6.9531E-09 | 7.85E-12 |
| 21 | 0 | 5.8382E-08 | -1.6466E-10 | -7.4745E-13 |
| 28 | 0 | 1.7112E-06 | -5.3162E-09 | 0 |
| 29 | 0 | -1.631E-06 | -1.7956E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.8 | mm | 0.163 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 147 | mm | 0.588 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
