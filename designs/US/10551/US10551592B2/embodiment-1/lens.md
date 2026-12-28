# Miniature camera lens, 6 elements, 4.342 mm, f/2.2

- lens: US10551592B2/embodiment-1
- source: US10551592B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.342
- f_number: 2.2
- half_field_deg: 41.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.342 mm at f/2.2, with a half field of
41.56 degrees.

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
- Half field: 41.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 1.992 | 0.49 | 1.5891 / 61.25 | 1 in the patent, element 1, asphere |
| 3 | 32.214 | 0.04 | air | 2 in the patent, asphere |
| 4 | 5.556 | 0.23 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.054 | 0.354 | air | 4 in the patent, asphere |
| 6 | -5.057 | 0.23 | 1.8929 / 20.36 | 5 in the patent, element 3, asphere |
| 7 | -7.29 | 0.229 | air | 6 in the patent, asphere |
| 8 | 45.363 | 0.519 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -24.514 | 0.593 | air | 8 in the patent, asphere |
| 10 | 13.346 | 0.634 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.272 | 0.78 | air | 10 in the patent, asphere |
| 12 | -1.629 | 0.31 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 7.163 | 0.133 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.3054E-03 | 6.0072E-03 | -2.1927E-02 | 7.957E-03 | 6.4963E-03 | -4.9998E-03 | 0 |
| 3 | 0 | 2.7112E-02 | -3.1849E-02 | 7.7046E-03 | 9.3813E-03 | 7.6124E-03 | -3.6599E-03 | -3.4263E-03 |
| 4 | 8.2658 | -3.6615E-03 | -2.1761E-02 | 1.9632E-02 | 1.5897E-02 | 3.2361E-04 | -3.1575E-03 | -1.813E-03 |
| 5 | 0 | -4.982E-02 | -6.6585E-03 | -5.3567E-03 | 1.2185E-03 | 6.852E-03 | 4.9986E-03 | -4.0611E-03 |
| 6 | 15.375 | -1.7451E-02 | 4.67E-02 | -1.4058E-02 | 1.3724E-03 | 1.287E-03 | -1.0348E-04 | 1.8579E-03 |
| 7 | 32.078 | -1.1581E-04 | 6.6046E-02 | 1.7664E-02 | -1.4806E-02 | 3.7118E-03 | -3.3321E-03 | 2.08E-03 |
| 8 | 0 | -8.3534E-02 | 3.7981E-02 | -1.4002E-03 | -5.4953E-04 | 3.3357E-04 | -5.4972E-04 | 1.9828E-04 |
| 9 | 0 | -8.3608E-02 | 7.831E-03 | -4.101E-03 | 2.3471E-03 | -7.2783E-04 | 3.891E-05 | 1.2738E-04 |
| 10 | -84.201 | -1.8277E-02 | 2.2438E-03 | -2.7986E-03 | 3.177E-04 | 4.6761E-07 | 1.8541E-06 | 5.9435E-07 |
| 11 | -0.26806 | 3.147E-02 | 2.9079E-03 | -1.98E-03 | 2.701E-04 | 3.6912E-06 | 3.089E-07 | -3.8816E-07 |
| 12 | -3.2743 | -4.2496E-02 | 7.1289E-03 | 1.5299E-04 | -5.8596E-05 | -5.5472E-06 | 1.1725E-06 | -7.0237E-08 |
| 13 | 4.1711 | -2.8928E-02 | 3.1243E-03 | -2.4361E-04 | 6.2177E-06 | -4.6391E-06 | 7.9256E-07 | -4.0169E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.342 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.56 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
