# Miniature camera lens, 4 elements, 2.83 mm, f/2.07

- lens: US9223062B2/example-6
- source: US9223062B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.07
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.83 mm at f/2.07, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.563 | 0.605 | 1.5346 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -8.93 | 0.151 | air | 2 in the patent, asphere |
| 4 | -7.948 | 0.302 | 1.6349 / 23.97 | 3 in the patent, element 2, asphere |
| 5 | 5.952 | 0.454 | air | 4 in the patent, asphere |
| 6 | -2.016 | 0.579 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.779 | 0.03 | air | 6 in the patent, asphere |
| 8 | 2.79 | 0.561 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.766 | 0.4 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.515 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6856 | -6.38E-02 | 2.866E-01 | -1.437E+00 | 2.805E+00 | -3.18E+00 | 1.125E+00 | 0 |
| 3 | 0 | -1.748E-01 | -3.185E-01 | 6.212E-01 | -1.198E+00 | 1.61E+00 | -9.787E-01 | 0 |
| 4 | 0 | -1.496E-01 | -1.797E-01 | 3.008E-02 | 1.03E+00 | -6.575E-01 | -8.697E-02 | 0 |
| 5 | -16.75 | 7.795E-02 | -2.064E-01 | 3.906E-01 | -2.371E-01 | -1.852E-02 | 1.715E-01 | 0 |
| 6 | 0 | 9.035E-02 | -1.247E-01 | -1.449E-01 | 2.789E-01 | -2.116E-01 | -3.118E-02 | 0 |
| 7 | -0.5822 | 4.909E-01 | -6.34E-01 | 8.313E-01 | -5.957E-01 | 2.12E-01 | 5.078E-03 | 0 |
| 8 | 0 | -2.338E-01 | 1.072E-01 | -1.605E-02 | -1.779E-03 | 6.111E-04 | 4.171E-06 | -7.167E-06 |
| 9 | -4.97 | -1.114E-01 | 5.741E-02 | -2.184E-02 | 4.516E-03 | -2.749E-04 | -5.087E-05 | 6.625E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.4 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
