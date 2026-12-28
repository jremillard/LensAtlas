# Miniature camera lens, 4 elements, 1.74 mm, f/2.41

- lens: US8941772B2/embodiment-3
- source: US8941772B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.74
- f_number: 2.41
- half_field_deg: 39.32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 1.74 mm at f/2.41, with a half field of 39.32 degrees.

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
- Half field: 39.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 0.86 | 0.28 | 1.5346 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | 2.211 | 0.115 | air | 2 in the patent, asphere |
| 4 | 1.098 | 0.2 | 1.5346 / 56.16 | 3 in the patent, element 2, asphere |
| 5 | 1.098 | 0.202 | air | 4 in the patent, asphere |
| 6 | -1.502 | 0.378 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.391 | 0.02 | air | 6 in the patent, asphere |
| 8 | 104.897 | 0.261 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.452 | 0.12 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.415 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.025 | 2.177E-01 | -8.872E-01 | -7.061E+00 | -1.026E+01 | 0 | 0 | 0 |
| 3 | -36.95 | -1.379E+00 | -2.551E+00 | -4.31E+00 | 5.293E+01 | 0 | 0 | 0 |
| 4 | -11.04 | -1.121E+00 | -9.762E+00 | -2.261E+00 | 2.446E+02 | 0 | 0 | 0 |
| 5 | 1.544 | -4.286E-01 | -8.324E+00 | 9.874E+00 | 1.156E+02 | -1.186E+02 | 0 | 0 |
| 6 | -25.62 | 9.979E-02 | -2.732E+00 | 7.564E+01 | -8.263E+02 | 4.4E+03 | -1.162E+04 | 1.264E+04 |
| 7 | -3.943 | -1.293E+00 | 6.545E+00 | -1.379E+01 | 2.042E+01 | 1.122E+02 | -4.084E+02 | 3.131E+02 |
| 8 | 0 | -1.6E+00 | 2.889E+00 | -1.195E+00 | 8.953E-01 | -1.774E+00 | -2.413E+00 | 3.475E+00 |
| 9 | -7.364 | -1.251E+00 | 3.134E+00 | -6.197E+00 | 8.038E+00 | -6.68E+00 | 3.234E+00 | -7.514E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.74 | mm | 0.00696 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.32 deg | 1.234 | mm | 0.0247 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces.
- The printed half field 39.32° and image height 1.234 mm do not agree: 1.234 mm corresponds to
  about 35°.
- **Doubtful value** `ih` (calculated 1.4333): the printed IH 1.234 is the image height for about 35
  degrees (the table's surfaces give almost no distortion); at the printed ω the chief ray reaches
  about 1.43.
