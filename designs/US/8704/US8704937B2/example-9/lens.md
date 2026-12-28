# Miniature camera lens, 4 elements, 2.488 mm, f/2.8

- lens: US8704937B2/example-9
- source: US8704937B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.488
- f_number: 2.8
- half_field_deg: 44.44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Optics, Inc. from the patent "Imaging optical system,
imaging device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.488 mm at f/2.8, with a half field of 44.44 degrees.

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
- Half field: 44.437 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.066 | air | stop |
| 2 | 2.593 | 0.721 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -1.516 | 0.335 | air | asphere |
| 4 | -0.688 | 0.413 | 1.63469 / 23.87 | element 2, asphere |
| 5 | -1.746 | 0.05 | air | asphere |
| 6 | 4.054 | 0.569 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -1.665 | 0.052 | air | asphere |
| 8 | 1.129 | 0.39 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 0.663 | 1.102 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -26.167 | -1.3843E-02 | 6.6185E-02 | -2.2487E+00 | 3.3092E+00 | 0 | 0 |
| 3 | 1.3404 | -1.2825E-01 | -2.7582E-01 | 1.0503E+00 | -1.1451E+00 | 0 | 0 |
| 4 | -3.5347 | -6.1618E-01 | 1.4182E+00 | -1.7818E-01 | -1.3677E+00 | 8.3358E-01 | 0 |
| 5 | -3.8318 | -6.7111E-02 | 2.7159E-01 | -4.4531E-03 | -7.2669E-02 | 2.4874E-02 | 0 |
| 6 | 4.2126 | -1.4113E-01 | 3.6733E-01 | -4.6435E-01 | 2.6402E-01 | -6.1567E-02 | 0 |
| 7 | -1.422 | 3.6606E-02 | 3.4651E-01 | -3.8031E-01 | 1.6704E-01 | -2.7598E-02 | 0 |
| 8 | -9.3481 | -2.1989E-01 | 4.6513E-02 | 4.3422E-02 | -3.1836E-02 | 9.4895E-03 | -1.1218E-03 |
| 9 | -3.3563 | -2.1162E-01 | 1.179E-01 | -4.7528E-02 | 1.2668E-02 | -2.0994E-03 | 1.6122E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.488 | mm | 0.00995 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.437 deg | 2.434 | mm | 0.0487 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
