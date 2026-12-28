# Miniature camera lens, 4 elements, 2.822 mm, f/2.04

- lens: US11567296B2/embodiment-5
- source: US11567296B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.822
- f_number: 2.04
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.822 mm at f/2.04, with a half field of
38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop in the patent, stop |
| 2 | 1.403 | 0.802 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 156.843 | 0.251 | air | 2 in the patent, asphere |
| 4 | -1.917 | 0.291 | 1.6359 / 23.82 | 3 in the patent, element 2, asphere |
| 5 | -9.986 | 0.234 | air | 4 in the patent, asphere |
| 6 | 21.102 | 0.668 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.762 | 0.048 | air | 6 in the patent, asphere |
| 8 | 2.828 | 0.35 | 1.5438 / 56.03 | 7 in the patent, element 4, asphere |
| 9 | 0.563 | 0.506 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.367 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.4593 | 2.0878E-01 | 7.4588E-01 | -7.8961E+00 | 3.5555E+01 | -8.8912E+01 | 1.1603E+02 | -6.1859E+01 |
| 3 | 997.71 | -2.7407E-01 | -1.549E-02 | -1.5315E-01 | -1.3824E+00 | 2.9653E+00 | 1.5325E+00 | -4.3968E+00 |
| 4 | -46.752 | -1.138E+00 | 1.3838E+00 | -2.3102E+00 | 8.9457E+00 | -2.1246E+01 | 3.021E+01 | -1.924E+01 |
| 5 | 50.186 | -2.5708E-01 | -7.3865E-01 | 5.3829E+00 | -1.4297E+01 | 2.2599E+01 | -1.8661E+01 | 6.1077E+00 |
| 6 | -10.236 | 1.6693E-01 | -6.5662E-01 | 1.185E+00 | -1.2115E+00 | 6.9651E-01 | -2.1019E-01 | 1.9958E-02 |
| 7 | -1.1545 | 8.5232E-01 | -1.6828E+00 | 2.2238E+00 | -1.6534E+00 | 6.9132E-01 | -1.5661E-01 | 1.5138E-02 |
| 8 | -217.81 | -3.064E-01 | -8.395E-02 | 4.4942E-01 | -3.5547E-01 | 1.3226E-01 | -2.4666E-02 | 1.8588E-03 |
| 9 | -5.2225 | -3.0017E-01 | 2.9812E-01 | -2.1625E-01 | 1.0328E-01 | -3.0315E-02 | 4.8819E-03 | -3.2744E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.822 | mm | 0.0113 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
