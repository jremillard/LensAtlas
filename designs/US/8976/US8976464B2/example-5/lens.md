# Miniature camera lens, 4 elements, 1.76 mm, f/2.2

- lens: US8976464B2/example-5
- source: US8976464B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.76
- f_number: 2.2
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 1.76 mm at f/2.2, with a half field of 35.1 degrees.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.035 | air | stop in the patent, stop |
| 2 | 1.27 | 0.384 | 1.5346 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -1.232 | 0.02 | air | 2 in the patent, asphere |
| 4 | -5.534 | 0.2 | 1.6355 / 23.91 | 3 in the patent, element 2, asphere |
| 5 | 1.729 | 0.245 | air | 4 in the patent, asphere |
| 6 | -1.137 | 0.412 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.502 | 0.02 | air | 6 in the patent, asphere |
| 8 | 1.341 | 0.333 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.455 | 0.2 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.405 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.4541 | -3.084E-01 | -7.05E-01 | -1.609E+00 | -2.963E+01 | 0 | 0 | 0 |
| 3 | 4.591 | 7.617E-01 | -1.061E+01 | 5.039E+01 | -1.09E+02 | 1.444E+02 | 0 | 0 |
| 4 | 17.97 | 5.023E-01 | -8.662E+00 | 7.578E+00 | 1.558E+02 | -3.645E+02 | 0 | 0 |
| 5 | 4.667 | 3.349E-01 | -2.397E+00 | -1.151E+01 | 7.875E+01 | -1.199E+02 | 0 | 0 |
| 6 | -0.7661 | 1.142E+00 | -8.712E-01 | -3.114E+00 | 0 | 0 | 0 | 0 |
| 7 | -0.8945 | 1.679E+00 | -5.138E+00 | 1.819E+01 | -3.585E+01 | 2.639E+01 | 0 | 0 |
| 8 | 1.646 | -1.785E+00 | 3.772E+00 | -8.154E+00 | 7.245E+00 | 3.028E+00 | -1.057E+01 | 2.789E+00 |
| 9 | -4.904 | -7.319E-01 | 1.488E+00 | -2.646E+00 | 2.945E+00 | -1.926E+00 | 6.179E-01 | -6.409E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.1 deg | 1.23 | mm | 0.0246 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
