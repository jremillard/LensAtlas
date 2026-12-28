# Miniature camera lens, 4 elements, 2.99 mm, f/2.5

- lens: US8773771B2/example-9
- source: US8773771B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- f_number: 2.5
- half_field_deg: 37.63
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.99 mm at f/2.5, with a half field of 37.63 degrees.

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
- Half field: 37.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop |
| 2 | 2.222 | 0.75 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -1.464 | 0.05 | air | asphere |
| 4 | -3.359 | 0.41 | 1.58366 / 30.31 | element 2, asphere |
| 5 | 2.058 | 0.44 | air | asphere |
| 6 | -3.72 | 0.74 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -0.62 | 0.11 | air | asphere |
| 8 | -7.332 | 0.4 | 1.53368 / 55.9 | element 4, asphere |
| 9 | 0.798 | 0.68 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.382 | -8.39984E-02 | -4.00715E-02 | -2.32847E-01 | 9.21794E-02 | -5.00696E-02 | 0 | 0 |
| 3 | -11.244 | -3.61412E-01 | 3.52396E-01 | -2.22552E-01 | -3.05449E-02 | -1.21648E-02 | 0 | 0 |
| 4 | -63.354 | -2.52595E-01 | 1.62626E-01 | 2.31615E-01 | -8.98057E-02 | -4.32192E-02 | 0 | 0 |
| 5 | -12.2 | 5.49801E-02 | -7.4469E-02 | 3.91594E-02 | 2.66605E-02 | -6.31817E-03 | 0 | 0 |
| 6 | -2.432 | -1.35459E-01 | 3.4533E-01 | -2.81284E-01 | 7.03665E-02 | 2.92459E-03 | 1.93672E-03 | -8.07542E-03 |
| 7 | -3.251 | -2.94075E-01 | 3.35069E-01 | -1.0705E-01 | 1.34157E-02 | 8.54903E-04 | 2.39373E-04 | 3.43445E-04 |
| 8 | 0.887 | -1.63656E-04 | -1.09321E-05 | -9.97062E-06 | -9.19578E-06 | 0 | 0 | 0 |
| 9 | -7.157 | -8.1282E-02 | 2.17617E-02 | -4.97833E-03 | 4.09491E-04 | -6.11565E-06 | -1.21975E-06 | -1.48942E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.012 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.63 deg | 2.291 | mm | 0.0458 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
