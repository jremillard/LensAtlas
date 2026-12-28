# Miniature camera lens, 4 elements, 1.53 mm

- lens: US9513463B2/embodiment-1
- source: US9513463B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.53
- f_number: not given
- half_field_deg: 40.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographic lens and
electronic apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 1.53 mm, with
a half field of 40.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.443 | 0.475 | 1.545 / 56.1 | element 1, stop, asphere |
| 2 | -1.339 | 0.03 | air | asphere |
| 3 | 16.227 | 0.2 | 1.64 / 23.2 | element 2, asphere |
| 4 | 1.366 | 0.157 | air | asphere |
| 5 | -1.844 | 0.448 | 1.545 / 56.1 | element 3, asphere |
| 6 | -0.766 | 0.03 | air | asphere |
| 7 | 0.755 | 0.332 | 1.545 / 56.1 | element 4, asphere |
| 8 | 0.459 | 0.228 | air | asphere |
| 9 | infinity | 0.11 | 1.517 / 64.2 |  |
| 10 | infinity | 0.292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 2.55 | -6.52E-01 | 7.12E+00 | -9.16E+01 | 3.55E+02 | -4E-05 | 2.7E-08 |
| 2 | 3.69 | -5.43E-03 | -2.42E+00 | 4.05E+01 | -1.33E+02 | -4.51E+00 | -2.9E-06 |
| 3 | 0 | -5.05E-01 | -1.18E+00 | 2.46E+01 | -2.33E+01 | -1.74E+02 | 4.69E+01 |
| 4 | 0.32 | 1.06E-01 | -2.59E+00 | 5.26E+00 | 2.82E+01 | -8.67E+01 | 3.04E+00 |
| 5 | 8.14 | 1.83E+00 | -4.29E+00 | 6.31E+00 | 4.36E+00 | -1.94E+01 | 3.94E+01 |
| 6 | -1.19 | -1.82E-01 | 3.3E+00 | -9.2E+00 | 1.19E+01 | 1.63E+00 | -7.54E+00 |
| 7 | -6.25 | -9.47E-01 | 7.23E-01 | -3.58E-01 | -1.68E-01 | 8.61E-01 | -4.95E-01 |
| 8 | -2.89 | -8.54E-01 | 1.43E+00 | -1.73E+00 | 1.25E+00 | -4.9E-01 | 6.87E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.53 | mm | 0.00612 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.75 deg | 1.33 | mm | 0.0266 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, aspheric terms.
