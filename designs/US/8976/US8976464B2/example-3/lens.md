# Miniature camera lens, 4 elements, 2.22 mm, f/2.2

- lens: US8976464B2/example-3
- source: US8976464B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.22
- f_number: 2.2
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.22 mm at f/2.2, with a half field of 33.9 degrees.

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
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.057 | air | stop in the patent, stop |
| 2 | 1.459 | 0.471 | 1.5346 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -1.849 | 0.057 | air | 2 in the patent, asphere |
| 4 | -7.075 | 0.245 | 1.6355 / 23.91 | 3 in the patent, element 2, asphere |
| 5 | 2.247 | 0.272 | air | 4 in the patent, asphere |
| 6 | -1.218 | 0.547 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.55 | 0.027 | air | 6 in the patent, asphere |
| 8 | 2.105 | 0.374 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.6 | 0.25 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.557 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.682E-02 | -3.605E-02 | -2.638E+00 | 8.511E+00 | -2.045E+01 | 0 | 0 |
| 3 | 0 | 6.039E-01 | -5.741E+00 | 1.34E+01 | -1.344E+01 | 0 | 0 | 0 |
| 4 | 0 | 7.73E-01 | -7.379E+00 | 1.496E+01 | -7.892E+00 | -4.153E-01 | 0 | 0 |
| 5 | 0 | 5.671E-01 | -3.803E+00 | 8.367E+00 | -1.203E+01 | 8.802E+00 | 0 | 0 |
| 6 | 0 | 7.032E-01 | -8.101E-01 | 4.171E+00 | -1.146E+01 | 9.421E+00 | 0 | 0 |
| 7 | -3.614 | -4.822E-01 | 1.24E+00 | -1.314E+00 | 2.831E+00 | -2.137E+00 | 0 | 0 |
| 8 | 0 | -5.708E-01 | 6.124E-01 | -4.352E-01 | 1.394E-01 | 4.478E-02 | -2.988E-02 | 0 |
| 9 | -6.128 | -4.01E-01 | 5.405E-01 | -6.86E-01 | 5.965E-01 | -3.325E-01 | 1.019E-01 | -1.235E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.22 | mm | 0.00888 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.9 deg | 1.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
