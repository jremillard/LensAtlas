# Miniature camera lens, 6 elements, 3.8 mm, f/2.1

- lens: US10409038B2/embodiment-2
- source: US10409038B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.1
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.8 mm at f/2.1, with a half field of 38.2
degrees.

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
- Half field: 38.205 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.401 | 0.24 | 1.6355 / 23.97 | 1 in the patent, element 1, asphere |
| 3 | 1.706 | 0.049 | air | 2 in the patent, asphere |
| 4 | 1.819 | 0.556 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -14.761 | 0.729 | air | 4 in the patent, asphere |
| 6 | 25.177 | 0.377 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 3.953 | 0.253 | air | 6 in the patent, asphere |
| 8 | -2.6 | 0.434 | 1.8208 / 42.71 | 7 in the patent, element 4, asphere |
| 9 | -1.781 | 0.03 | air | 8 in the patent, asphere |
| 10 | 4.634 | 0.338 | 1.7738 / 47.17 | 9 in the patent, element 5, asphere |
| 11 | 34.045 | 1.032 | air | 10 in the patent, asphere |
| 12 | -2.185 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 12.501 | 0.112 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.112 | 4.2423E-04 | -3.4291E-02 | -3.9266E-02 | 5.6277E-02 | 3.4915E-02 | -1.0343E-01 | 5.1851E-02 |
| 3 | -5.8833 | -2.9487E-03 | -1.9142E-02 | -5.6773E-02 | 9.4631E-02 | -4.5874E-02 | -1.0252E-02 | 1.3962E-02 |
| 4 | -5.1481 | 4.6521E-02 | 1.1143E-02 | -3.3151E-02 | 3.8427E-02 | -7.3822E-03 | -1.0748E-02 | 4.1129E-03 |
| 5 | 0 | -3.247E-02 | 5.0506E-03 | 2.2172E-02 | -3.6509E-02 | 3.3685E-02 | -1.8385E-02 | 2.5887E-03 |
| 6 | 0 | -1.9224E-01 | -2.8431E-03 | 6.6901E-02 | -8.0933E-02 | -2.8726E-03 | 6.6754E-02 | -3.3589E-02 |
| 7 | 0 | -1.62E-01 | 4.7436E-02 | -1.4489E-02 | 2.4191E-03 | 1.8638E-03 | -1.6234E-03 | 5.2755E-04 |
| 8 | 1.894 | 5.0916E-02 | -1.612E-02 | 1.4258E-02 | 5.5988E-04 | -1.7527E-03 | -1.1199E-04 | 3.3715E-04 |
| 9 | -3.5117 | -5.2682E-02 | 8.0633E-03 | 7.3017E-03 | -6.5393E-04 | -1.373E-04 | 2.001E-04 | -5.3397E-05 |
| 10 | 0 | -1.7806E-02 | 2.1962E-03 | -1.0211E-04 | -1.1457E-04 | 2.3809E-06 | 9.1189E-06 | -2.6874E-06 |
| 11 | 0 | -1.3647E-03 | 2.2501E-03 | 4.2101E-04 | -9.1673E-05 | -3.6479E-05 | -1.7509E-06 | 1.1205E-06 |
| 12 | -2.7248 | -2.9458E-02 | 6.3532E-03 | 6.5019E-04 | -8.4784E-05 | -1.232E-05 | -1.2189E-06 | 4.0417E-07 |
| 13 | 9.1565 | -2.247E-02 | 2.2797E-03 | -2.304E-05 | -1.2988E-05 | -3.5609E-06 | 5.1836E-08 | 5.122E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.205 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
