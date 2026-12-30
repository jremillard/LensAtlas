# Miniature camera lens, 7 elements, 4.001 mm

- lens: US12742948B2/embodiment-4
- source: US12742948B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.001
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 13 aspheric surfaces. The focal length is 4.001 mm.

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
| 1 | 19.054 | 1.222 | 1.6385 / 55.47 | element 1 |
| 2 | 6.268 | 6.478 | air | asphere |
| 3 | -36.621 | 4.399 | 1.661 / 20.53 | element 2, asphere |
| 4 | 8.317 | 0.392 | air | asphere |
| 5 | 3.999 | 2.824 | 1.6153 / 25.94 | element 3, asphere |
| 6 | -95.225 | 0.529 | air | asphere |
| 7 | 6.416 | 1.456 | 1.6192 / 63.85 | element 4, asphere |
| 8 | -4.48 | 0.058 | air | asphere |
| 9 | 40.043 | 0.694 | 1.661 / 20.53 | element 5, asphere |
| 10 | 3.808 | 0.755 | air | asphere |
| 11 | -3004.57 | 1.229 | 1.5346 / 55.69 | element 6, asphere |
| 12 | -10.626 | 1.479 | air | asphere |
| 13 | 5.678 | 0.881 | 1.6153 / 25.94 | element 7, asphere |
| 14 | 2.908 | 0.601 | air | asphere |
| 15 | infinity | 0.3 | 1.5233 / 54.52 |  |
| 16 | infinity | 0.523 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.365 | 0 | 0 | 0 | 0 | 0 | 3.945E+00 | 0 |
| 3 | 47.73 | 1.649E-03 | -7.549E-05 | 4.888E-06 | -3.294E-07 | 1.819E-08 | -7.317E-10 | 1.842E-11 |
| 4 | -2.141 | 9.888E-03 | -1.439E-03 | 6.679E-04 | -2.197E-04 | 5.573E-05 | -9.219E-06 | 8.747E-07 |
| 5 | 0.4227 | 3.261E-03 | -1.287E-03 | 3.672E-04 | -8.35E-05 | 2.017E-05 | -3.84E-06 | 4.129E-07 |
| 6 | -8725 | -8.435E-03 | -9.304E-04 | 5.099E-03 | -5.158E-03 | 3.1E-03 | -1.13E-03 | 2.435E-04 |
| 7 | -3.076 | -1.016E-02 | -2.357E-04 | 1.4E-03 | -1.335E-03 | 5.89E-04 | -1.17E-04 | 1.558E-05 |
| 8 | -14.01 | -3.129E-02 | 1.044E-02 | -3.856E-03 | 1.046E-03 | -1.7E-04 | 1.092E-05 | -6.447E-07 |
| 9 | 76.57 | -2.641E-02 | 8.197E-03 | -3.218E-03 | 1.074E-03 | -2.898E-04 | 5.89E-05 | -8.113E-06 |
| 10 | -5.703 | -4.911E-03 | 1.72E-03 | -4.46E-04 | 7.246E-05 | -9.247E-06 | 9.288E-07 | -6.405E-08 |
| 11 | 1583000 | -7.821E-03 | 3.268E-03 | -1.175E-03 | 3.425E-04 | -6.857E-05 | 8.951E-06 | -7.345E-07 |
| 12 | -27.13 | -1.392E-02 | 3.372E-03 | -7.398E-04 | 1.339E-04 | -1.632E-05 | 1.402E-06 | -8.357E-08 |
| 13 | -23.55 | -2.207E-02 | 4.818E-04 | 3.358E-04 | -6.301E-05 | 6.13E-06 | -3.562E-07 | 1.229E-08 |
| 14 | -4.821 | -1.683E-02 | 2.199E-03 | -2.145E-04 | 1.464E-05 | -7.028E-07 | 2.268E-08 | -4.654E-10 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | -2.525E-13 | 1.511E-15 |
| 4 | -4.377E-08 | 9.327E-10 |
| 5 | -2.12E-08 | 4.443E-10 |
| 6 | -2.819E-05 | 1.348E-06 |
| 7 | 9.958E-07 | -2.298E-06 |
| 8 | 6.774E-08 | 8.812E-08 |
| 9 | 6.902E-07 | -3.085E-08 |
| 10 | 3.35E-09 | -3.42E-10 |
| 11 | 3.336E-08 | -6.739E-10 |
| 12 | 2.818E-09 | -3.263E-11 |
| 13 | -2.32E-10 | 1.848E-12 |
| 14 | 5.502E-12 | -2.74E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.001 | mm | 0.016 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
