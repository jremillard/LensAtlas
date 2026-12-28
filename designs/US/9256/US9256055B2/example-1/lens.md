# Miniature camera lens, 7 elements, 4.54 mm, f/1.64

- lens: US9256055B2/example-1
- source: US9256055B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
- f_number: 1.64
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 4.54 mm at f/1.64, with a half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.902 | 0.415 | 1.5346 / 56.16 | element 1, asphere |
| 2 | 2.154 | 0.372 | air | asphere |
| 3 | infinity | -0.31 | air | stop |
| 4 | 2.804 | 0.835 | 1.5346 / 56.16 | element 2, asphere |
| 5 | -4.629 | 0.025 | air | asphere |
| 6 | 2.635 | 0.281 | 1.6355 / 23.911 | element 3, asphere |
| 7 | 1.229 | 0.215 | air | asphere |
| 8 | 10.737 | 0.39 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -6.667 | 0.504 | air | asphere |
| 10 | -2.053 | 0.475 | 1.6355 / 23.911 | element 5, asphere |
| 11 | -2.334 | 0.033 | air | asphere |
| 12 | 2.335 | 0.392 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 5.444 | 0.504 | air | asphere |
| 14 | -4.682 | 0.3 | 1.5438 / 55.57 | element 7, asphere |
| 15 | 4.277 | 0.06 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.198 |  |
| 17 | infinity | 0.711 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.585E-02 | -1.346E-02 | 3.021E-03 | -7.914E-03 | 3.743E-03 | -5.404E-04 | -8.605E-06 |
| 2 | 0 | -3.053E-02 | -1.724E-02 | -1.056E-03 | 3.264E-04 | 2.72E-04 | 7.458E-05 | -5.306E-05 |
| 4 | 0 | 1.738E-02 | -2.979E-03 | 6.816E-03 | -2.504E-04 | -3.703E-04 | 4.421E-05 | 2.125E-05 |
| 5 | 0 | 8.35E-02 | -3.576E-02 | 3.944E-03 | 5.485E-03 | -2.325E-03 | 1.804E-04 | 7.832E-10 |
| 6 | -22.44 | -7.495E-02 | 4.811E-03 | 7.677E-03 | -4.413E-04 | -5.191E-04 | -5.45E-09 | -2.786E-10 |
| 7 | -5.106 | 2.786E-03 | -2.679E-02 | 2.158E-02 | 2.014E-03 | -8.549E-03 | 4.813E-03 | -3.777E-12 |
| 8 | 0 | 1.333E-01 | -2.718E-02 | -2.275E-02 | 4.214E-03 | 7.364E-03 | -3.03E-03 | 0 |
| 9 | 0 | 1.166E-01 | 8.934E-03 | -2.356E-02 | 6.432E-03 | 8.451E-05 | -3.635E-04 | 0 |
| 10 | 0 | 1.826E-01 | -1.172E-01 | 4.533E-02 | -5.34E-03 | -1.253E-03 | 2.332E-10 | 9.965E-12 |
| 11 | -1.36 | 2.895E-02 | -1.823E-02 | 1.721E-04 | 3.419E-03 | -3.69E-04 | 1.495E-05 | -7.93E-05 |
| 12 | -10.57 | -6.43E-03 | -3.412E-02 | 6.072E-03 | 2.003E-04 | -3.274E-05 | -5.291E-06 | 1.691E-06 |
| 13 | 0 | 1.46E-02 | -4.644E-02 | 1.435E-02 | -2.257E-03 | 1.691E-04 | 1.634E-06 | 5.86E-07 |
| 14 | 2.518 | -4.876E-02 | 1.146E-02 | 7.163E-04 | -7.095E-05 | -2.653E-05 | 2.233E-07 | 4.051E-07 |
| 15 | -33.54 | -4.782E-02 | 8.143E-03 | -6.599E-04 | 2.774E-05 | -1.581E-06 | -9.307E-07 | 1.71E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.3 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
