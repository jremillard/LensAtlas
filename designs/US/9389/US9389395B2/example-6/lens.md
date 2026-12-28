# Miniature camera lens, 4 elements, 2.69 mm, f/2.3

- lens: US9389395B2/example-6
- source: US9389395B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.69
- f_number: 2.3
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.69 mm at f/2.3, with a half field of 40 degrees.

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
| 1 | infinity | -0.09 | air | stop in the patent, stop |
| 2 | 1.654 | 0.687 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -3.474 | 0.016 | air | 2 in the patent, asphere |
| 4 | 7.265 | 0.19 | 1.6349 / 23.97 | 3 in the patent, element 2, asphere |
| 5 | 1.798 | 0.449 | air | 4 in the patent, asphere |
| 6 | -2.705 | 0.743 | 1.5348 / 55.66 | 5 in the patent, element 3, asphere |
| 7 | -0.659 | 0.016 | air | 6 in the patent, asphere |
| 8 | 2.214 | 0.384 | 1.5348 / 55.66 | 7 in the patent, element 4, asphere |
| 9 | 0.553 | 0.3 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.652 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.756E-02 | -2.12E-02 | -1.478E-01 | 0 | 0 | 0 | 0 |
| 3 | 0 | -1.587E-01 | -5.257E-02 | 5.446E-01 | -5.691E-01 | 0 | 0 | 0 |
| 4 | 0 | -2.207E-01 | -4.325E-02 | 9.343E-01 | -7.138E-01 | 0 | 0 | 0 |
| 5 | 0 | -5.637E-02 | -8.342E-02 | 4.008E-01 | -1.919E-01 | 0 | 0 | 0 |
| 6 | 0 | 1.287E-01 | -3.77E-01 | 5.127E-01 | -2.442E-01 | 0 | 0 | 0 |
| 7 | -4.39 | -2.762E-01 | 2.888E-01 | -3.85E-01 | 4.029E-01 | -1.363E-01 | 0 | 0 |
| 8 | 0 | -4.111E-01 | 1.268E-01 | 8.174E-02 | -7.91E-02 | 2.482E-02 | -2.983E-03 | 4.761E-05 |
| 9 | -4.537 | -1.893E-01 | 1.134E-01 | -5.001E-02 | 1.392E-02 | -2.08E-03 | 6.238E-05 | 1.332E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0108 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 2.29 | mm | 0.0458 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
