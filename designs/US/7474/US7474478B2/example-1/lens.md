# Miniature camera lens, 4 elements, 4.83 mm, f/2.88

- lens: US7474478B2/example-1
- source: US7474478B2
- example: Example 1, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.83
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.83 mm at f/2.88.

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
| 1 | 2.547 | 1 | 1.5318 / 56 | element 1, asphere |
| 2 | -5.329 | 0.1 | air | asphere |
| 3 | 8.764 | 0.58 | 1.583 / 30 | element 2, asphere |
| 4 | 1.829 | 0.7 | air | asphere |
| 5 | -14.166 | 1.18 | 1.5318 / 56 | element 3, asphere |
| 6 | -1.526 | 0.12 | air | asphere |
| 7 | 4.713 | 0.75 | 1.5318 / 56 | element 4, asphere |
| 8 | 1.27 | 0.6 | air | asphere |
| 9 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.816702 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.24608 | -7.24747E-03 | 2.86131E-03 | -8.01964E-03 | 4.22259E-03 | 0 |
| 2 | -13.8805 | 9.33357E-03 | 2.41644E-03 | 2.41086E-03 | -4.19755E-03 | 0 |
| 3 | 26.6729 | -3.03043E-02 | 6.88966E-03 | 1.66187E-02 | -1.03492E-02 | 0 |
| 4 | -1.43967 | -2.70965E-02 | 1.24262E-02 | 3.82507E-03 | -1.71026E-04 | -8.24292E-04 |
| 5 | -12.9781 | 4.66367E-02 | -2.51881E-02 | 8.11055E-03 | -1.12528E-03 | 9.06829E-05 |
| 6 | -5.4905 | -2.43556E-02 | 1.2271E-02 | -3.14517E-03 | 1.28855E-03 | -1.79633E-04 |
| 7 | 0.127233 | -8.84671E-02 | 1.81571E-02 | -7.71506E-04 | -1.02829E-04 | 7.06265E-06 |
| 8 | -6.0395 | -5.35156E-02 | 1.1543E-02 | -1.99213E-03 | 2.06251E-04 | -8.8123E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.83 | mm | 0.0193 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.82 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 2.815 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
