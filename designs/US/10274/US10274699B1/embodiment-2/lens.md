# Miniature camera lens, 6 elements, 4.204 mm, f/5.65

- lens: US10274699B1/embodiment-2
- source: US10274699B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.204
- f_number: 5.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.204 mm at f/5.65.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.768 | air | stop in the patent, stop |
| 2 | 2.579 | 0.633 | 1.4974 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 3.306 | 0.098 | air | 2 in the patent, asphere |
| 4 | 2.387 | 0.379 | 1.95 / 70 | 3 in the patent, element 2, asphere |
| 5 | 4.036 | 0.361 | air | 4 in the patent, asphere |
| 6 | -41.479 | 0.374 | 1.676132 / 24.26 | 5 in the patent, element 3, asphere |
| 7 | -41.479 | 0.167 | air | 6 in the patent, asphere |
| 8 | -2.772 | 0.767 | 1.480228 / 70 | 7 in the patent, element 4, asphere |
| 9 | -1.702 | 0.106 | air | 8 in the patent, asphere |
| 10 | -3.898 | 0.437 | 1.64277 / 25 | 9 in the patent, element 5, asphere |
| 11 | -5.276 | 0.27 | air | 10 in the patent, asphere |
| 12 | 2.197 | 0.743 | 2.057878 / 34.89 | 11 in the patent, element 6, asphere |
| 13 | 1.335515 | 0.567 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.542 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 |
|---|---|---|---|
| 2 | 0 | -1.7624E-01 | -2.0004142E-02 |
| 3 | 0 | -8.0212E+00 | -9.5674E-02 |
| 4 | 0 | -4.6532E+00 | -8.329667E-03 |
| 5 | 0 | 1.2434E+01 | -4.9040532E-02 |
| 6 | 0 | 1.3712E+03 | -7.9717655E-02 |
| 7 | 0 | -5.1473E+02 | -2.808545E-02 |
| 8 | 0 | 2.3012E+00 | 1.7645008E-02 |
| 9 | 0 | -2.4984E-01 | -2.652391E-03 |
| 10 | 0 | -2.8625E+01 | 7.857159E-02 |
| 11 | 0 | -1.0224E+01 | -1.014476E-01 |
| 12 | 0 | -2.6308E+01 | -1.014476E-01 |
| 13 | 0 | -1.0656E+01 | -1.366642E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.204 | mm | 0.0168 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
