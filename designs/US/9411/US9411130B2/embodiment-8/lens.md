# Miniature camera lens, 6 elements, 7.5 mm, f/1.88

- lens: US9411130B2/embodiment-8
- source: US9411130B2
- example: Embodiment 8, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 1.88
- half_field_deg: 33.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 7.5 mm at
f/1.88, with a half field of 33.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.211 | 1.28 | 1.53113 / 55.75 | element 1, asphere |
| 2 | 16.055 | 0.1 | air | asphere |
| 3 | infinity | 0.208 | air | stop |
| 4 | 4.178 | 0.58 | 1.65055 / 21.53 | element 2, asphere |
| 5 | 2.921 | 0.847 | air | asphere |
| 6 | -36.471 | 1.18 | 1.53113 / 55.75 | element 3, asphere |
| 7 | -7.156 | 0.175 | air | asphere |
| 8 | -5.858 | 0.7 | 1.65055 / 21.53 | element 4, asphere |
| 9 | -6 | 0.332 | air | asphere |
| 10 | -25.55 | 1.17 | 1.53113 / 55.75 | element 5, asphere |
| 11 | -1.815 | 0.244 | air | asphere |
| 12 | -4.805 | 0.58 | 1.53113 / 55.75 | element 6, asphere |
| 13 | 2.077 | 0.605 | air | asphere |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 6.242E-04 | 2.2E-04 | -2.353E-06 | 6.726E-06 | 0 |
| 2 | 0 | -1.129E-02 | 4.4E-03 | -7.993E-04 | 5.335E-05 | 0 |
| 4 | 0 | -2.906E-02 | 5.711E-03 | -8.446E-04 | 7.171E-06 | 0 |
| 5 | 0 | -2.2E-02 | 4.47E-03 | -5.047E-04 | 3.96E-05 | 0 |
| 6 | 0 | -9.394E-03 | 9.49E-04 | -3.007E-04 | 7.23E-05 | 0 |
| 7 | 0 | -3.739E-02 | 5.268E-03 | -3.138E-04 | 2.061E-05 | 0 |
| 8 | 0 | -2.974E-02 | 1.621E-03 | 7.105E-04 | -5.013E-05 | 0 |
| 9 | 0 | -1.046E-02 | -3.443E-04 | 1.029E-04 | 1.493E-05 | 0 |
| 10 | 0 | -1.819E-02 | 1.263E-03 | -7.883E-05 | 4.589E-06 | 0 |
| 11 | -5.283 | -1.662E-02 | 3.31E-03 | -2.003E-04 | 3.01E-06 | 0 |
| 12 | -1.705 | -8.573E-03 | 1.991E-03 | -1.183E-04 | 2.26E-06 | 0 |
| 13 | -9.59 | -9.915E-03 | 9.747E-04 | -7.707E-05 | 3.139E-06 | -5.35E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.051 | printed | TABLE-US-00023 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.29 deg | 4.9 | mm | 0.098 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
