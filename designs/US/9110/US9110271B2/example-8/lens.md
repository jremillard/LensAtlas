# Miniature camera lens, 7 elements, 6.781 mm, f/2.41

- lens: US9110271B2/example-8
- source: US9110271B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.781
- f_number: 2.41
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.781 mm at f/2.41, with a half field of 41.1 degrees.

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
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 5.591 | 0.683 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -9.809 | 0.04 | air | asphere |
| 4 | 5.913 | 0.545 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 3.081 | 0.721 | air | asphere |
| 6 | -50.31 | 1.051 | 1.5438 / 55.57 | element 3, asphere |
| 7 | -5 | 0.05 | air | asphere |
| 8 | 10.044 | 0.6 | 1.6349 / 23.97 | element 4, asphere |
| 9 | 6.265 | 0.646 | air | asphere |
| 10 | -3.634 | 1.187 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -1.933 | 0.053 | air | asphere |
| 12 | 12.725 | 0.7 | 1.6349 / 23.97 | element 6, asphere |
| 13 | 5.078 | 0.559 | air | asphere |
| 14 | 6.6328 | 1.048 | 1.5438 / 55.57 | element 7, asphere |
| 15 | 2.5287 | 0.8 | air | asphere |
| 16 | infinity | 0.3 | 1.564 / 51.3 |  |
| 17 | infinity | 0.651 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.481E-03 | -2.518E-03 | 6.727E-04 | -2.386E-04 | 0 | 0 | 0 |
| 3 | 0 | 5.909E-03 | -2.178E-03 | -5.293E-04 | 3.757E-05 | 0 | 0 | 0 |
| 4 | 0 | -7.624E-03 | 5.403E-03 | -1.979E-03 | 2.468E-04 | 0 | 0 | 0 |
| 5 | 0 | -2.388E-02 | 7.201E-03 | -1.836E-03 | 1.481E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.587E-03 | -2.098E-03 | 4.72E-05 | 0 | 0 | 0 | 0 |
| 7 | 0 | 3.146E-03 | -2.274E-03 | -1.889E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.446E-02 | 7.969E-04 | -1.764E-04 | 1.096E-05 | 0 | 0 | 0 |
| 9 | 0 | -1.687E-02 | 1.362E-03 | -1.744E-04 | 1.325E-05 | 0 | 0 | 0 |
| 10 | 0 | 1.502E-03 | 2.005E-03 | -3.06E-05 | -4.709E-06 | 0 | 0 | 0 |
| 11 | -2.635 | -1.141E-02 | 1.87E-03 | 1.255E-04 | -1.251E-05 | -8.425E-07 | 6.556E-08 | 0 |
| 12 | 0 | -2.939E-04 | -5.167E-04 | 1.423E-05 | -2.682E-06 | 1.745E-07 | 0 | 0 |
| 13 | 0 | -6.354E-03 | -1.23E-04 | 7.868E-06 | -2.382E-07 | 2.18E-08 | -7.869E-10 | 0 |
| 14 | 0 | -1.42E-02 | 5.713E-04 | 6.648E-06 | -9.358E-07 | 1.327E-08 | 2.601E-10 | -5.51E-12 |
| 15 | -5.592 | -8.556E-03 | 5.076E-04 | -2.127E-05 | 5.086E-07 | -6.517E-09 | 5.919E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.781 | mm | 0.0271 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.1 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
