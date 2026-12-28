# Miniature camera lens, 6 elements, 6.764 mm, f/2.4

- lens: US9291798B2/example-2
- source: US9291798B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.764
- f_number: 2.4
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 6.764 mm at f/2.4, with a half field of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.185 | air | stop |
| 2 | 4.053 | 1.066 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -8.816 | 0.101 | air | asphere |
| 4 | 35.089 | 0.5 | 1.6142 / 25.58 | element 2, asphere |
| 5 | 4.155 | 0.648 | air | asphere |
| 6 | 8.544 | 0.71 | 1.5346 / 56.16 | element 3, asphere |
| 7 | 29.084 | 0.609 | air | asphere |
| 8 | -4.038 | 1.305 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -2.016 | 0.053 | air | asphere |
| 10 | 11.903 | 0.79 | 1.6142 / 25.58 | element 5, asphere |
| 11 | 5.003 | 0.606 | air | asphere |
| 12 | 6.366 | 1.097 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.525 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.567 / 37.8 |  |
| 15 | infinity | 0.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.806E-03 | -1.408E-03 | 1.483E-04 | -2.127E-04 | 0 | 0 | 0 |
| 3 | 0 | 1.014E-02 | -6.129E-03 | -8.568E-04 | 2.706E-04 | 0 | 0 | 0 |
| 4 | 0 | 3.547E-03 | 6.567E-04 | -2.831E-03 | 6.58E-04 | 0 | 0 | 0 |
| 5 | 0 | -1.407E-02 | 7.185E-03 | -2.432E-03 | 3.266E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.733E-02 | 7.447E-04 | -4.76E-04 | 1.354E-04 | 0 | 0 | 0 |
| 7 | 0 | -8.408E-03 | -5.976E-04 | -1.198E-04 | 6.402E-05 | 0 | 0 | 0 |
| 8 | 0 | 2.757E-04 | 2.427E-03 | -2.805E-05 | -1.424E-05 | 0 | 0 | 0 |
| 9 | -2.706 | -1.128E-02 | 1.653E-03 | 1.199E-04 | -1.105E-05 | -5.852E-07 | 2.008E-08 | 0 |
| 10 | 0 | 1.201E-04 | -6.291E-04 | 2.665E-05 | -3.859E-06 | 1.975E-07 | 0 | 0 |
| 11 | 0 | -6.202E-03 | -1.038E-04 | 2.933E-06 | -1.143E-07 | 1.777E-08 | -6.163E-10 | 0 |
| 12 | 0 | -1.439E-02 | 5.183E-04 | 7.56E-06 | -8.6E-07 | 1.326E-08 | 1.495E-10 | -3.814E-12 |
| 13 | -5.182 | -8.058E-03 | 4.112E-04 | -1.829E-05 | 4.749E-07 | -6.914E-09 | 7.295E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.764 | mm | 0.0271 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.2 deg | 5.992 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
