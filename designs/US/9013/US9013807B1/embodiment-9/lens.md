# Miniature camera lens, 6 elements, 4.06 mm, f/2.4

- lens: US9013807B1/embodiment-9
- source: US9013807B1
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 2.4
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
4.06 mm at f/2.4, with a half field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.033 | air | stop |
| 2 | 29.658 | 0.676 | 1.548 / 45.7 | element 1, asphere |
| 3 | -2.405 | 0.156 | air | asphere |
| 4 | 5.59 | 0.455 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.096 | 0.379 | air | asphere |
| 6 | 5.262 | 0.843 | 1.53 / 55.8 | element 3, asphere |
| 7 | 10.96 | 0.334 | air | asphere |
| 8 | -5.738 | 0.828 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.211 | 0.12 | air | asphere |
| 10 | -3.418 | 0.28 | 1.639 / 23.5 | element 5, asphere |
| 11 | -4.855 | 0.1 | air | asphere |
| 12 | 2.421 | 0.59 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.017 | 1 | air | asphere |
| 14 | infinity | 0.32 | 1.517 / 64.2 |  |
| 15 | infinity | 0.248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -20 | -4.1162E-02 | -1.8413E-02 | 1.7887E-03 | -6.4028E-03 | 3.4221E-03 | -2.8363E-03 |
| 3 | -8.7242 | -5.5141E-02 | -1.5353E-02 | 5.18E-03 | -8.558E-04 | -1.9741E-03 | 6.7832E-04 |
| 4 | 1.3579 | -1.1588E-02 | -1.2903E-02 | 1.2563E-02 | -1.163E-02 | 5.8546E-03 | -1.0714E-03 |
| 5 | -7.9404 | 1.7304E-02 | -1.0442E-02 | 5.1732E-03 | -4.6934E-03 | 1.8873E-03 | -2.6095E-04 |
| 6 | -14.865 | -2.5842E-02 | 2.7247E-03 | 1.0219E-02 | -4.632E-03 | 5.8586E-04 | 0 |
| 7 | 2.7051 | -9.6997E-03 | -1.3957E-02 | 2.4823E-03 | -1.1661E-03 | 2.2387E-04 | 0 |
| 8 | -9.8715 | 2.6086E-02 | -2.3265E-03 | -9.2844E-03 | 4.0048E-03 | -1.0049E-03 | 1.2625E-04 |
| 9 | -2.3627 | 7.8269E-03 | -3.4892E-03 | 1.2542E-03 | 2.8958E-04 | -1.8065E-05 | 0 |
| 10 | -12.114 | 1.3984E-02 | -1.0614E-03 | -2.9724E-04 | 6.6994E-06 | 5.2044E-06 | 0 |
| 11 | -95.53 | -6.4613E-03 | 1.1091E-02 | -4.5094E-03 | 9.3504E-04 | -1.0195E-04 | 4.61E-06 |
| 12 | -1 | -6.7095E-02 | 4.7501E-03 | 4.5567E-04 | -8.2572E-05 | -2.0728E-06 | 7.501E-07 |
| 13 | -3.4491 | -2.9856E-02 | 4.0664E-03 | -4.028E-04 | 2.1325E-05 | -8.9169E-07 | 1.7036E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
