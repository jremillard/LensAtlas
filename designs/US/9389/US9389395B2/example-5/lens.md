# Miniature camera lens, 4 elements, 2.69 mm, f/2.31

- lens: US9389395B2/example-5
- source: US9389395B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.69
- f_number: 2.31
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.69 mm at f/2.31, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.115 | air | stop in the patent, stop |
| 2 | 1.283 | 0.502 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -13.026 | 0.028 | air | 2 in the patent, asphere |
| 4 | 12.004 | 0.19 | 1.6349 / 23.97 | 3 in the patent, element 2, asphere |
| 5 | 2.38 | 0.431 | air | 4 in the patent, asphere |
| 6 | -2.341 | 0.795 | 1.5348 / 55.66 | 5 in the patent, element 3, asphere |
| 7 | -0.646 | 0.016 | air | 6 in the patent, asphere |
| 8 | 2.628 | 0.374 | 1.5348 / 55.66 | 7 in the patent, element 4, asphere |
| 9 | 0.565 | 0.26 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.671 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.508E-02 | 1.467E-01 | -1.712E+00 | 4.703E+00 | -6.693E+00 | 0 | 0 |
| 3 | 0 | 4.801E-01 | -6.082E+00 | 1.918E+01 | -3.018E+01 | 1.84E+01 | 0 | 0 |
| 4 | 0 | 7.203E-01 | -6.676E+00 | 2.016E+01 | -3.003E+01 | 1.924E+01 | 0 | 0 |
| 5 | 0 | 4.629E-01 | -1.764E+00 | 3.438E+00 | 8.854E-01 | -1.273E+01 | 1.809E+01 | -7.426E+00 |
| 6 | 0 | 1.164E-01 | -2.306E-01 | -6.057E-01 | 2.361E+00 | -2.363E+00 | 5.751E-01 | 0 |
| 7 | -3.811 | -1.9E-01 | -4.011E-01 | 1.934E+00 | -3.932E+00 | 4.239E+00 | -2.185E+00 | 4.204E-01 |
| 8 | 0 | -6.137E-01 | 5.734E-01 | -4.925E-01 | 3.628E-01 | -1.642E-01 | 3.873E-02 | -3.681E-03 |
| 9 | -4.92 | -2.815E-01 | 2.572E-01 | -1.816E-01 | 8.481E-02 | -2.473E-02 | 4.022E-03 | -2.741E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0108 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 2.28 | mm | 0.0456 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
