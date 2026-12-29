# Miniature camera lens, 4 elements, 4.83 mm, f/3.29

- lens: US7474478B2/example-4
- source: US7474478B2
- example: Example 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.83
- f_number: 3.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 7 aspheric surfaces. The focal length
is 4.83 mm at f/3.29.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.306 | 0.94 | 1.5318 / 56 | element 1, asphere |
| 2 | -3.935 | 0.11 | air | conic |
| 3 | -10.405 | 0.6 | 1.583 / 30 | element 2, asphere |
| 4 | 1.949 | 0.71 | air | asphere |
| 5 | 24.384 | 1.33 | 1.58913 / 61.2 | element 3, asphere |
| 6 | -1.638 | 0.1 | air | asphere |
| 7 | 6.823 | 0.75 | 1.5318 / 56 | element 4, asphere |
| 8 | 1.361 | 0.6 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.791644 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.199988 | -6.48741E-04 | 1.53743E-03 | -1.692E-03 | 0 | 0 | 0 |
| 2 | -17.6347 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 13.8922 | -3.43784E-02 | 9.99487E-03 | -2.55895E-05 | 0 | 0 | 0 |
| 4 | -4.72869 | 4.96889E-03 | 4.56676E-03 | 1.11161E-03 | 0 | 0 | 0 |
| 5 | -38.3585 | 1.97972E-02 | -3.32695E-03 | 2.19949E-04 | 0 | 0 | 0 |
| 6 | -5.57146 | -2.80667E-02 | 1.65544E-02 | -1.15439E-03 | -2.40965E-04 | 2.77508E-05 | 0 |
| 7 | -50 | -5.41726E-02 | 1.68951E-02 | -1.75865E-03 | 5.87354E-05 | 8.86792E-07 | 0 |
| 8 | -6.08227 | -4.18467E-02 | 9.09918E-03 | -1.52774E-03 | 1.63764E-04 | -5.94103E-06 | -9.54291E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.83 | mm | 0.0193 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.79 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 2.815 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
