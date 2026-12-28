# Miniature camera lens, 4 elements, 2.407 mm, f/2.538

- lens: US8730594B2/table-8
- source: US8730594B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.407
- f_number: 2.538
- half_field_deg: 36.36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens for solid-state
image pickup element". It has 4 elements and 8 aspheric surfaces. The focal length is 2.407 mm at
f/2.54, with a half field of 36.36 degrees.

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
- Half field: 36.3638 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 1.828655 | 0.54 | 1.534622 / 56.1603 | element 1, asphere |
| 3 | -1.448327 | 0.03 | air | asphere |
| 4 | -70 | 0.29 | 1.61422 / 25.5765 | element 2, asphere |
| 5 | 1.536613 | 0.508 | air | asphere |
| 6 | -3.017346 | 0.581 | 1.544135 / 55.9763 | element 3, asphere |
| 7 | -0.553742 | 0.121 | air | asphere |
| 8 | -4.132343 | 0.3 | 1.534622 / 56.1603 | element 4, asphere |
| 9 | 0.672351 | 0.5 | air | asphere |
| 10 | infinity | 0.145 | 1.516798 / 64.1983 |  |
| 11 | infinity | 0.1689028 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.097046 | -1.87716E-01 | -3.52317E-01 | -2.92021E-01 | -1.326514E+00 | -4.37678E-01 | 0 | 0 |
| 3 | -18.516 | -8.41805E-01 | 1.3369839E+00 | -1.708886E+00 | -5.82648E-01 | 8.575601E-01 | 0 | 0 |
| 4 | 0 | -2.61876E-01 | 1.896679E-01 | 1.2708499E+00 | -1.769024E+00 | 3.121499E-01 | 0 | 0 |
| 5 | -10.53838 | 1.425138E-01 | -2.78336E-01 | 1.932812E-01 | 1.0513113E+00 | -1.808684E+00 | 0 | 0 |
| 6 | -121.5627 | -6.8146E-01 | 1.8590665E+00 | -2.649019E+00 | -5.87734E-01 | 2.3180044E+00 | 4.9996944E+00 | -7.723394E+00 |
| 7 | -3.909484 | -5.96883E-01 | 1.164584E+00 | -1.005769E+00 | -3.3447E-02 | 3.653742E-01 | 2.763737E-01 | -2.26011E-01 |
| 8 | 0 | -8.2771E-02 | 4.51084E-02 | -4.477E-03 | 0 | 0 | 0 | 0 |
| 9 | -7.159382 | -1.97447E-01 | 1.22276E-01 | -7.4262E-02 | 2.58038E-02 | -4.979E-03 | 4.232E-04 | -6.72E-05 |
| 11 | -1.708886 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.407 | mm | 0.00963 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
