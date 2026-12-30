# Miniature camera lens, 7 elements, 4.732 mm

- lens: US12204077B2/embodiment-1
- source: US12204077B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.732
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.732 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.995 | 0.829 | 1.545 / 55.81 | element 1, asphere |
| 2 | 10.457 | 0.113 | air | asphere |
| 3 | 6.698 | 0.24 | 1.67 / 19.39 | element 2, asphere |
| 4 | 3.522 | 0.406 | air | asphere |
| 5 | 23.683 | 0.24 | 1.67 / 19.39 | element 3, asphere |
| 6 | 28.591 | 0.088 | air | asphere |
| 7 | -26.222 | 0.535 | 1.545 / 55.81 | element 4, asphere |
| 8 | -38.821 | 0.175 | air | asphere |
| 9 | 5.049 | 0.4 | 1.5661 / 37.71 | element 5, asphere |
| 10 | 4.159 | 0.285 | air | asphere |
| 11 | 3.038 | 0.553 | 1.545 / 55.81 | element 6, asphere |
| 12 | -7.862 | 0.633 | air | asphere |
| 13 | -4.013 | 0.39 | 1.5346 / 55.69 | element 7, asphere |
| 14 | 3.136 | 0.204 | air | asphere |
| 15 | infinity | 0.21 | 1.5163 / 64.14 |  |
| 16 | infinity | 0.469 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.0771E-03 | 1.2553E-02 | -2.4473E-02 | 2.7264E-02 | -1.7197E-02 |
| 2 | 0 | -4.0384E-02 | 5.3136E-02 | -4.5664E-02 | 2.4139E-02 | -5.2605E-03 |
| 3 | 0 | -8.1407E-02 | 1.1455E-01 | -1.0248E-01 | 7.9227E-02 | -5.1069E-02 |
| 4 | 0 | -5.3015E-02 | 8.5104E-02 | -7.1095E-02 | 4.9847E-02 | -2.406E-02 |
| 5 | 0 | -3.0764E-02 | -1.3222E-01 | 3.239E-01 | -5.1485E-01 | 5.2436E-01 |
| 6 | 0 | 4.2167E-02 | -3.0397E-01 | 7.0121E-01 | -1.12E+00 | 1.2341E+00 |
| 7 | 0 | 8.376E-02 | -2.7459E-01 | 5.2532E-01 | -7.221E-01 | 6.6845E-01 |
| 8 | 0 | -4.3022E-02 | 2.6128E-02 | -5.8368E-02 | 4.4967E-02 | -1.7753E-02 |
| 9 | 0 | -1.5287E-01 | 1.5922E-01 | -1.6849E-01 | 1.1649E-01 | -6.0077E-02 |
| 10 | 0 | -1.9246E-01 | 1.2897E-01 | -9.5806E-02 | 6.6293E-02 | -4.3306E-02 |
| 11 | 0.071852 | -3.5486E-02 | -1.8704E-02 | -8.7463E-03 | 3.5288E-02 | -3.5624E-02 |
| 12 | 0 | 9.8737E-02 | -9.4484E-02 | 5.3166E-02 | -1.9118E-02 | 3.393E-03 |
| 13 | 0 | -6.281E-02 | -4.3953E-02 | 4.4535E-02 | -1.4683E-02 | 2.6179E-03 |
| 14 | -0.43758 | -9.6538E-02 | 1.289E-02 | 4.4466E-03 | -2.9004E-03 | 7.6154E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.732 | mm | 0.0189 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
