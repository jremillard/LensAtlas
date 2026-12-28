# Miniature camera lens, 5 elements, 4.564 mm, f/2.04

- lens: US9417432B2/example-9
- source: US9417432B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.564
- f_number: 2.04
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.564 mm at f/2.04, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop |
| 2 | 1.984 | 0.66 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -26.272 | 0.064 | air | asphere |
| 4 | 4.609 | 0.2 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 1.854 | 0.533 | air | asphere |
| 6 | 17.177 | 0.842 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -14.223 | 0.533 | air | asphere |
| 8 | 100 | 0.509 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -2.431 | 0.651 | air | asphere |
| 10 | -16.367 | 0.5 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.8 | 0.32 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 9.373E-03 | -9.14E-03 | 1.778E-02 | -8.929E-03 | 2.285E-03 | 0 | 0 |
| 3 | 0 | 2.497E-02 | 2.119E-02 | -1.839E-02 | -6.421E-04 | 1.041E-03 | 0 | 0 |
| 4 | 0 | -1.037E-01 | 1.643E-01 | -1.476E-01 | 5.17E-02 | -7.764E-03 | 0 | 0 |
| 5 | 0 | -1.312E-01 | 1.696E-01 | -1.285E-01 | 4.25E-02 | -2.368E-03 | 0 | 0 |
| 6 | 0 | -4.321E-02 | 2.798E-02 | -2.11E-02 | 1.253E-02 | -2.199E-03 | 0 | 0 |
| 7 | 0 | -3.338E-02 | -2.933E-02 | 2.487E-02 | -1.085E-02 | 2.199E-03 | 0 | 0 |
| 8 | 0 | 4.173E-02 | -4.588E-02 | 1.638E-02 | -4.309E-03 | 5.012E-04 | 0 | 0 |
| 9 | -5.419 | 5.114E-02 | -3.014E-02 | 7.383E-03 | -4.408E-04 | -7.65E-05 | 8.375E-06 | 0 |
| 10 | 0 | -1E-01 | 1.388E-02 | 5.371E-03 | -1.929E-03 | 2.569E-04 | -1.628E-05 | 4.087E-07 |
| 11 | -6.142 | -6.715E-02 | 2.141E-02 | -4.918E-03 | 7.725E-04 | -8.051E-05 | 4.862E-06 | -1.24E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.564 | mm | 0.0183 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.744 | mm | 0.0749 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
