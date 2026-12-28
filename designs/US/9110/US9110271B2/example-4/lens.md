# Miniature camera lens, 7 elements, 6.91 mm, f/2.4

- lens: US9110271B2/example-4
- source: US9110271B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.91
- f_number: 2.4
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.91 mm at f/2.4, with a half field of 40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 3.909 | 0.727 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 500 | 0.053 | air | asphere |
| 4 | 4.925 | 0.45 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 3.448 | 0.603 | air | asphere |
| 6 | -57.008 | 1.105 | 1.5438 / 55.57 | element 3, asphere |
| 7 | -5 | 0.317 | air | asphere |
| 8 | -5.137 | 0.6 | 1.6349 / 23.97 | element 4, asphere |
| 9 | 113.766 | 0.173 | air | asphere |
| 10 | -5.583 | 1.255 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -2.301 | 0.053 | air | asphere |
| 12 | 6.823 | 0.737 | 1.6349 / 23.97 | element 6, asphere |
| 13 | 6.696 | 1.028 | air | asphere |
| 14 | 44.7468 | 1 | 1.5346 / 56.16 | element 7, asphere |
| 15 | 3.2663 | 0.8 | air | asphere |
| 16 | infinity | 0.3 | 1.564 / 51.3 |  |
| 17 | infinity | 0.422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.504E-03 | -6.007E-04 | 5.905E-04 | -1.954E-04 | 0 | 0 | 0 |
| 3 | 0 | 4.631E-03 | 1.143E-03 | -1.217E-03 | 2.229E-05 | 0 | 0 | 0 |
| 4 | 0 | -1.322E-02 | 4.807E-03 | -2.279E-03 | 1.741E-04 | 0 | 0 | 0 |
| 5 | 0 | -2.172E-02 | 4.213E-03 | -1.538E-03 | 1.088E-04 | 0 | 0 | 0 |
| 6 | 0 | -8.638E-03 | -1.861E-03 | -2.196E-04 | 0 | 0 | 0 | 0 |
| 7 | 0 | -2.794E-03 | -2.571E-03 | -3.078E-04 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.772E-02 | -3.861E-04 | -4.941E-04 | 3.213E-05 | 0 | 0 | 0 |
| 9 | 0 | -1.741E-02 | 1.286E-03 | -1.585E-04 | 2.416E-05 | 0 | 0 | 0 |
| 10 | 0 | -1.542E-04 | 1.571E-03 | -4.206E-05 | -4.702E-06 | 0 | 0 | 0 |
| 11 | -2.803 | -1.114E-02 | 1.826E-03 | 1.158E-04 | -1.314E-05 | -8.268E-07 | 6.918E-08 | 0 |
| 12 | 0 | -1.283E-03 | -5.2E-04 | 2.243E-05 | -2.367E-06 | 1.112E-07 | 0 | 0 |
| 13 | 0 | -3.696E-03 | -2.537E-04 | 5.157E-06 | -1.905E-07 | 2.684E-08 | -5.278E-10 | 0 |
| 14 | 0 | -1.326E-02 | 5.94E-04 | 7.406E-06 | -9.038E-07 | 1.326E-08 | 1.455E-10 | -3.43E-12 |
| 15 | -6.299 | -8.438E-03 | 5.314E-04 | -2.122E-05 | 4.927E-07 | -7.646E-09 | 7.431E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.91 | mm | 0.0276 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.5 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
