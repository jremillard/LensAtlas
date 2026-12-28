# Miniature camera lens, 6 elements, 4.133 mm, f/2.2

- lens: US10466446B2/embodiment-1
- source: US10466446B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.133
- f_number: 2.2
- half_field_deg: 43.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.133 mm at f/2.2, with a half field of
43.15 degrees.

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
- Half field: 43.145 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop in the patent, stop |
| 2 | 2.048 | 0.465 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.702 | 0.04 | air | 2 in the patent, asphere |
| 4 | 6.349 | 0.215 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 4.929 | 0.386 | air | 4 in the patent, asphere |
| 6 | -4.139 | 0.21 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -11.925 | 0.113 | air | 6 in the patent, asphere |
| 8 | 4.677 | 0.34 | 1.7292 / 54.68 | 7 in the patent, element 4, asphere |
| 9 | 13.797 | 0.75 | air | 8 in the patent, asphere |
| 10 | 11.654 | 0.709 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.263 | 0.878 | air | 10 in the patent, asphere |
| 12 | -1.739 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.835 | 0.135 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.8745E-03 | -6.642E-03 | -2.1287E-03 | -2.1129E-03 | -1.2947E-02 | 1.886E-03 | 0 |
| 3 | 0 | -4.2551E-02 | -8.4827E-03 | 1.9384E-03 | -1.7359E-02 | -1.5904E-03 | 2.099E-03 | 3.7697E-03 |
| 4 | -34.74 | -3.0228E-02 | 2.426E-03 | 1.7691E-02 | 1.1601E-02 | -2.2991E-03 | -2.7639E-03 | 1.8973E-03 |
| 5 | 0 | -2.3657E-02 | 7.9115E-04 | 2.0405E-02 | 6.4607E-03 | 7.2663E-03 | 4.097E-03 | -4.2687E-03 |
| 6 | 11.323 | -1.4236E-02 | -4.3103E-03 | -1.2029E-03 | 8.1826E-03 | 5.9851E-03 | 4.451E-03 | 3.2157E-03 |
| 7 | 87.855 | -4.8912E-02 | 4.0996E-02 | 5.0752E-03 | -1.0189E-02 | 6.4013E-03 | -3.7014E-03 | 1.7491E-03 |
| 8 | 0 | -1.0239E-01 | 4.2579E-02 | -1.9874E-03 | -9.4859E-04 | 1.3813E-04 | 4.733E-05 | -1.6139E-05 |
| 9 | 0 | -6.9627E-02 | 9.4496E-03 | -5.3983E-04 | 3.3284E-03 | -3.1271E-04 | 1.5593E-04 | -4.8282E-05 |
| 10 | 28.024 | -2.5392E-02 | 5.6462E-03 | -3.2694E-03 | 2.5422E-04 | -2.7858E-06 | 2.2097E-06 | 8.2806E-07 |
| 11 | -0.31859 | 2.0383E-02 | 5.0824E-03 | -1.7556E-03 | 2.7052E-04 | -4.8455E-06 | -9.823E-07 | -1.3313E-07 |
| 12 | -2.9053 | -4.2255E-02 | 7.718E-03 | 1.1457E-04 | -6.3269E-05 | -5.757E-06 | 1.2919E-06 | -5.0685E-08 |
| 13 | 3.6554 | -3.06E-02 | 3.1883E-03 | -2.2439E-04 | 5.6163E-06 | -4.8262E-06 | 8.2119E-07 | -4.1125E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.133 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.145 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
