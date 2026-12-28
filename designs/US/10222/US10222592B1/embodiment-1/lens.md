# Miniature camera lens, 6 elements, 3.801 mm, f/2.1

- lens: US10222592B1/embodiment-1
- source: US10222592B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.801
- f_number: 2.1
- half_field_deg: 38.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.801 mm at f/2.1, with a half field of
38.23 degrees.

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
- Half field: 38.235 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.379 | 0.24 | 1.6355 / 23.97 | 1 in the patent, element 1, asphere |
| 3 | 1.723 | 0.048 | air | 2 in the patent, asphere |
| 4 | 1.778 | 0.598 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -12.027 | 0.502 | air | 4 in the patent, asphere |
| 6 | -35.247 | 0.309 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 7.796 | 0.242 | air | 6 in the patent, asphere |
| 8 | -2.458 | 0.811 | 1.5445 / 55.99 | 7 in the patent, element 4, asphere |
| 9 | -1.324 | 0.03 | air | 8 in the patent, asphere |
| 10 | 2.735 | 0.23 | 1.713 / 53.94 | 9 in the patent, element 5, asphere |
| 11 | 3.522 | 0.997 | air | 10 in the patent, asphere |
| 12 | -2.821 | 0.24 | 1.713 / 53.94 | 11 in the patent, element 6, asphere |
| 13 | 6.592 | 0.139 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.7051 | -6.8886E-03 | -4.6134E-02 | -4.1424E-02 | 6.2695E-02 | 2.7995E-02 | -1.1692E-01 | 6.586E-02 |
| 3 | -5.8133 | -1.3617E-02 | -4.1146E-02 | -7.0812E-02 | 1.0699E-01 | -3.7518E-02 | -2.9775E-02 | 2.4927E-02 |
| 4 | -4.5072 | 5.1391E-02 | 1.2103E-02 | -3.1864E-02 | 3.9782E-02 | -6.847E-03 | -9.8506E-03 | 4.6814E-03 |
| 5 | 0 | -4.1914E-02 | 6.7563E-03 | 4.1676E-02 | -3.8708E-02 | 2.0857E-02 | -1.9939E-02 | 7.6414E-03 |
| 6 | 0 | -2.4674E-01 | -1.1264E-02 | 5.0201E-02 | -8.1479E-02 | 4.7944E-03 | 7.0267E-02 | -3.6213E-02 |
| 7 | 0 | -1.804E-01 | 4.536E-02 | -1.3034E-02 | 1.3566E-03 | 2.7149E-03 | -9.4761E-04 | 9.4154E-04 |
| 8 | 2.3712 | 3.8442E-02 | -2.2965E-02 | 1.5131E-02 | 5.7201E-04 | -2.1773E-03 | 1.7818E-04 | 9.8868E-04 |
| 9 | -1.9702 | -6.3929E-02 | 4.8788E-03 | 4.732E-03 | -9.1783E-04 | -1.3271E-04 | 3.8626E-04 | -6.6584E-05 |
| 10 | 0 | -3.3997E-02 | 1.2187E-03 | -4.8235E-04 | -2.5819E-04 | -3.9215E-06 | 1.8397E-05 | -5.5012E-06 |
| 11 | 0 | -1.465E-02 | -1.2119E-03 | 1.5806E-04 | -5.8902E-05 | -2.5209E-05 | -1.5457E-07 | 1.1965E-06 |
| 12 | -8.1722 | -3.2507E-02 | 4.8425E-03 | 4.9378E-04 | -9.6168E-05 | -1.1429E-05 | -5.7813E-07 | 6.5176E-07 |
| 13 | 4.7125 | -3.6638E-02 | 3.3663E-03 | -6.3639E-06 | -3.1883E-05 | -6.5078E-06 | -8.2518E-08 | 1.1337E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.801 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.235 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
