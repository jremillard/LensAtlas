# Miniature camera lens, 5 elements, 4.564 mm, f/2.04

- lens: US9417432B2/example-6
- source: US9417432B2
- example: Example 6, TABLE-US-00006 in text.md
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
| 2 | 1.985 | 0.656 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -44.041 | 0.071 | air | asphere |
| 4 | 4.656 | 0.2 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 1.9 | 0.545 | air | asphere |
| 6 | 17.604 | 0.789 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -12.132 | 0.584 | air | asphere |
| 8 | 100 | 0.525 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -2.328 | 0.605 | air | asphere |
| 10 | -12.184 | 0.5 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.786 | 0.32 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.549 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 9.328E-03 | -8.81E-03 | 1.682E-02 | -8.126E-03 | 2.096E-03 | 0 | 0 |
| 3 | 0 | 1.345E-02 | 2.967E-02 | -2.014E-02 | -1.478E-03 | 1.406E-03 | 0 | 0 |
| 4 | 0 | -1.082E-01 | 1.624E-01 | -1.366E-01 | 4.25E-02 | -5.303E-03 | 0 | 0 |
| 5 | 0 | -1.233E-01 | 1.586E-01 | -1.138E-01 | 3.296E-02 | -2.819E-05 | 0 | 0 |
| 6 | 0 | -4.5E-02 | 2.751E-02 | -2.136E-02 | 1.261E-02 | -2.167E-03 | 0 | 0 |
| 7 | 0 | -3.71E-02 | -2.382E-02 | 2.114E-02 | -9.663E-03 | 2.083E-03 | 0 | 0 |
| 8 | 0 | 3.656E-02 | -3.679E-02 | 1.176E-02 | -2.875E-03 | 3.193E-04 | 0 | 0 |
| 9 | -5.05 | 5.38E-02 | -3.186E-02 | 9.143E-03 | -1.15E-03 | 4.356E-05 | 1.088E-06 | 0 |
| 10 | 0 | -8.915E-02 | 7.584E-03 | 7.44E-03 | -2.312E-03 | 2.966E-04 | -1.843E-05 | 4.563E-07 |
| 11 | -6.142 | -6.515E-02 | 2.05E-02 | -4.684E-03 | 7.389E-04 | -7.743E-05 | 4.67E-06 | -1.18E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.564 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.744 | mm | 0.0749 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
