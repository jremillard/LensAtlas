# Wide-angle lens, 5 elements, 2.03 mm

- lens: US11226471B2/embodiment-4
- source: US11226471B2
- example: Embodiment 4, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: not given
- half_field_deg: 56.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.03 mm, with a half field of 56.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 56.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.626 | 0.5607 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.436 | 0.9939 | air | asphere |
| 3 | infinity | 0.2465 | air | stop in the patent, stop |
| 4 | 18.7795 | 1.0585 | 1.53 / 55.8 | 3 in the patent, element 2, asphere |
| 5 | -3.3205 | 0.0531 | air | 4 in the patent, asphere |
| 6 | 6.0796 | 0.7303 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -17.0918 | 1.0523 | air | 6 in the patent, asphere |
| 8 | -9.4753 | 0.6792 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -2.635 | 0.05 | air | 8 in the patent, asphere |
| 10 | 2.6414 | 1.2568 | 1.62 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 4.0675 | 0.543 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.5656 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.8509E-02 | -2.345E-03 | -4.5646E-04 | -9.9159E-06 | 9.708E-06 | 2.0726E-06 | -3.5303E-07 |
| 2 | 0 | 3.8669E-02 | 9.0798E-03 | 4.4786E-03 | -8.7981E-03 | -2.0173E-15 | -6.2024E-17 | -1.9349E-18 |
| 4 | 0 | -1.3291E-02 | 4.8394E-04 | -6.116E-03 | 1.8879E-03 | -2.9145E-14 | -5.9201E-16 | -1.2255E-17 |
| 5 | 0 | -1.8485E-02 | -5.4299E-03 | 1.0664E-03 | -7.1994E-04 | -2.9156E-14 | -5.9201E-16 | -1.2255E-17 |
| 6 | 0 | -2.6105E-03 | 1.6317E-04 | 3.6449E-05 | -8.4081E-06 | -2.9257E-14 | -5.9293E-16 | -1.2205E-17 |
| 7 | 0 | -1.1898E-03 | -9.4546E-05 | -8.179E-05 | -1.1827E-05 | -2.8675E-14 | -5.9037E-16 | -1.2283E-17 |
| 8 | 0 | 8.1072E-05 | -6.7499E-04 | 2.375E-05 | 1.5372E-05 | -1.2478E-07 | -6.0865E-16 | -1.2361E-17 |
| 9 | 0 | 4.5229E-03 | 1.9497E-03 | 1.848E-04 | 1.0784E-05 | -2.9913E-14 | -5.7895E-16 | -1.2183E-17 |
| 10 | 0 | -1.2586E-02 | -1.6313E-03 | -1.3523E-04 | -4.0942E-05 | -2.3649E-08 | -5.8617E-16 | -1.2377E-17 |
| 11 | 0 | 1.4921E-02 | -5.2059E-03 | -1.2672E-04 | 3.8428E-05 | -5.372E-15 | -8.1462E-17 | -2.051E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
