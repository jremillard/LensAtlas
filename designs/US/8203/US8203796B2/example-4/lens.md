# Miniature camera lens, 5 elements, 4.37 mm

- lens: US8203796B2/example-4
- source: US8203796B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.37
- f_number: 2.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.37 mm.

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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.449 | 0.55 | 1.53071 / 55.71 | element 1, asphere |
| 3 | -6.171 | 0.06 | air | asphere |
| 4 | 5.948 | 0.33 | 1.63494 / 23.91 | element 2, asphere |
| 5 | 1.443 | 0.28 | air | asphere |
| 6 | 19.919 | 0.34 | 1.60352 / 28.21 | element 3, asphere |
| 7 | -19.991 | 0.43 | air | asphere |
| 8 | -2.719 | 0.34 | 1.60352 / 28.21 | element 4, asphere |
| 9 | -1.699 | 0.7 | air | asphere |
| 10 | -1.722 | 0.81 | 1.53071 / 55.71 | element 5, asphere |
| 11 | -11.154 | 0.25 | air | asphere |
| 12 | infinity | 0.2 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.117 | -1.18556E-03 | -6.58231E-03 | -2.32639E-02 | 3.01692E-02 |
| 3 | -11.751 | 7.53795E-02 | -9.31862E-02 | 1.1025E-01 | 4.78478E-03 |
| 4 | -174.63 | 4.88256E-02 | -5.68098E-02 | 1.4692E-01 | -3.82802E-02 |
| 5 | -0.092 | -1.63449E-01 | 2.78687E-01 | -2.5407E-01 | 1.68844E-01 |
| 6 | 41.914 | -7.82489E-02 | -5.97126E-02 | 2.9517E-01 | -1.61574E-01 |
| 7 | 101.771 | -6.86789E-02 | -8.41227E-02 | 1.1013E-01 | 3.83175E-02 |
| 8 | 0.915 | -4.702E-02 | -6.88395E-02 | -2.66452E-03 | -2.39501E-02 |
| 9 | 0.332 | 6.15674E-02 | 2.48501E-02 | -4.90039E-03 | 2.29803E-03 |
| 10 | -1.112 | 5.82775E-02 | -7.14819E-03 | 6.34866E-04 | -4.04834E-05 |
| 11 | -636.32 | -2.12631E-02 | -1.50144E-03 | -4.38711E-04 | 6.36103E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.37 | mm | 0.0175 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the text prints this F-number.
