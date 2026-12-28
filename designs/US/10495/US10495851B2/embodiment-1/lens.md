# Miniature camera lens, 6 elements, 3.973 mm, f/2.1

- lens: US10495851B2/embodiment-1
- source: US10495851B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.973
- f_number: 2.1
- half_field_deg: 36.91
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.973 mm at f/2.1, with a half field of
36.91 degrees.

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
- Half field: 36.91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 1.9444 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.4906 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.6595 | 0.594 | 1.5441 / 56.12 | 3 in the patent, element 2, asphere |
| 5 | -16.0256 | 0.577 | air | 4 in the patent, asphere |
| 6 | -5.1965 | 0.327 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -24.9676 | 0.452 | air | 6 in the patent, asphere |
| 8 | -2.6613 | 0.291 | 1.713 / 53.87 | 7 in the patent, element 4, asphere |
| 9 | -2.1236 | 0.03 | air | 8 in the patent, asphere |
| 10 | 3.7467 | 0.644 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -8.7924 | 0.671 | air | 10 in the patent, asphere |
| 12 | -1.9472 | 0.231 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 5.09 | 0.134 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.2955 | -4.5681E-02 | 6.557E-03 | -2.0478E-02 | -1.2598E-01 | 2.5238E-01 | -2.0181E-01 | 6.4079E-02 |
| 3 | -5.1963 | -1.4963E-02 | 2.4625E-02 | -2.4185E-01 | 3.7989E-01 | -3.5131E-01 | 1.8508E-01 | -3.8022E-02 |
| 4 | -7.2991 | 8.0153E-02 | 1.0647E-02 | -1.1517E-01 | 1.7632E-01 | -7.3715E-02 | -1.7938E-02 | 1.4958E-02 |
| 5 | 103.06 | -3.7481E-02 | 1.0864E-02 | 8.0553E-02 | -2.022E-01 | 3.2238E-01 | -2.4749E-01 | 6.7578E-02 |
| 6 | -5.8464 | -1.8103E-01 | -6.4047E-03 | 8.2479E-02 | -2.8615E-02 | -1.1267E-02 | 4.5837E-02 | -3.6105E-02 |
| 7 | -102.19 | -1.4203E-01 | 1.6931E-02 | 2.2039E-02 | 6.6084E-03 | 3.3351E-03 | -4.1001E-03 | 3.2995E-04 |
| 8 | 2.3537 | 9.3548E-02 | -6.0035E-02 | 1.2488E-02 | 7.3975E-03 | -1.874E-03 | -3.2015E-03 | 1.8851E-03 |
| 9 | -6.7161 | -4.1361E-02 | 2.2013E-02 | -5.5531E-03 | -1.9052E-03 | -4.5824E-04 | 1.6072E-04 | 2.6785E-04 |
| 10 | -3.3509 | -6.8533E-02 | 1.6622E-02 | -5.2166E-03 | -8.601E-04 | 2.2821E-04 | 1.0414E-04 | -1.1189E-05 |
| 11 | 19.717 | -6.0501E-03 | -1.1032E-02 | 3.5373E-04 | 2.4111E-04 | 2.9189E-05 | 6.1545E-06 | 1.2728E-06 |
| 12 | -2.6742 | -5.3305E-02 | 7.4048E-03 | 1.2295E-03 | -8.4119E-05 | -3.6153E-05 | -5.6002E-06 | 1.2279E-06 |
| 13 | 0.14169 | -6.3052E-02 | 1.5426E-02 | -1.9123E-03 | 1.0602E-05 | 9.1788E-06 | 6.7453E-07 | -1.2249E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.973 | mm | 0.0159 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.91 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
