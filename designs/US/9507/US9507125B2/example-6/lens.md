# Miniature camera lens, 7 elements, 7.47 mm, f/2.4

- lens: US9507125B2/example-6
- source: US9507125B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.47
- f_number: 2.4
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.47 mm at f/2.4, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.228 | 0.485 | 1.5438 / 55.57 | element 1, asphere |
| 2 | 21.299 | 0.185 | air | asphere |
| 3 | infinity | 0.071 | air | stop |
| 4 | -17.571 | 0.527 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -6.745 | 0.018 | air | asphere |
| 6 | 4.767 | 0.453 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 2.643 | 0.312 | air | asphere |
| 8 | 9.287 | 0.552 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -11.453 | 1.01 | air | asphere |
| 10 | -2.332 | 1.363 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.306 | 0.02 | air | asphere |
| 12 | 6.453 | 1.5 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 4.512 | 1.21 | air | asphere |
| 14 | -6.0891 | 0.774 | 1.6142 / 25.58 | element 7, asphere |
| 15 | -95 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.684 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.587E-03 | -2.348E-03 | -1.446E-04 | 0 | 0 | 0 | 0 |
| 2 | 0 | -8.307E-03 | 1.567E-03 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 9.881E-03 | 1.348E-03 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 5.442E-03 | -1.394E-03 | -1.481E-03 | 3.659E-04 | 0 | 0 | 0 |
| 6 | -29.7 | -1.009E-02 | -3.885E-04 | -1.77E-05 | 1.067E-04 | 0 | 0 | 0 |
| 7 | -7.426 | -4.272E-03 | 1.278E-03 | 2.871E-04 | -1.215E-04 | 2.015E-05 | -7.263E-07 | 0 |
| 8 | 0 | -1.655E-03 | 1.102E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 4.557E-03 | 1.515E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 1.858E-02 | -1.713E-03 | 3.873E-04 | 0 | 0 | 0 | 0 |
| 11 | -0.8168 | -2.357E-03 | 5.729E-04 | -1.264E-04 | 0 | 0 | 0 | 0 |
| 12 | 0 | -1.879E-02 | 8.013E-04 | -8.057E-05 | 0 | 0 | 0 | 0 |
| 13 | 0 | -1.394E-02 | 5.864E-04 | -2.756E-05 | 2.617E-07 | 0 | 0 | 0 |
| 14 | 0 | -4.41E-05 | 4.363E-05 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -5.882E-03 | 2.12E-04 | -1.138E-06 | -2.542E-08 | -5.281E-10 | 2.265E-11 | -1.851E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.47 | mm | 0.0299 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.3 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
