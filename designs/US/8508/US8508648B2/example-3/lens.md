# Miniature camera lens, 4 elements, 3.521 mm, f/2.15

- lens: US8508648B2/example-3
- source: US8508648B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.521
- f_number: 2.15
- half_field_deg: 38.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.521 mm at f/2.15, with a half field of 38.84 degrees.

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
- Half field: 38.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.12 | 0.675 | 1.5311 / 56 | element 1, asphere |
| 3 | 14.085 | 0.16 | air | asphere |
| 4 | 4.355 | 0.3358 | 1.585 / 30 | element 2, asphere |
| 5 | 2.679 | 0.448 | air | asphere |
| 6 | -1.763 | 0.64 | 1.5311 / 56 | element 3, asphere |
| 7 | -1.212 | 0.1047 | air | asphere |
| 8 | 1.3 | 0.622 | 1.5311 / 56 | element 4, asphere |
| 9 | 0.936 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.996 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2011926 | 4.474444E-03 | -8.050007E-02 | 1.105939E-01 | -1.175094E-01 | 0 | 0 | 0 |
| 3 | 0 | -1.532164E-01 | -1.331893E-01 | 1.589361E-01 | -9.474531E-02 | 0 | 0 | 0 |
| 4 | 0 | -1.874644E-01 | -3.946004E-01 | 3.959899E-01 | -3.055247E-02 | -3.860543E-02 | -2.224384E-03 | 0 |
| 5 | 1.544106 | 2.066459E-03 | -2.627288E-01 | 2.779627E-01 | -9.01083E-02 | -2.16289E-02 | 1.531997E-02 | 0 |
| 6 | -16.19538 | -9.809241E-03 | 1.411887E-01 | -1.075657E-01 | 2.99848E-02 | 2.706104E-03 | -3.165825E-03 | 0 |
| 7 | -1.037851 | -1.282144E-02 | 4.784513E-02 | 1.469272E-02 | -4.113369E-03 | 9.159603E-04 | -6.784094E-04 | 0 |
| 8 | -8.105715 | -1.396818E-01 | 7.24201E-02 | -3.573891E-02 | 1.453834E-02 | -4.055814E-03 | 4.552089E-04 | 9.047104E-06 |
| 9 | -4.97416 | -9.060108E-02 | 2.414853E-02 | -2.729651E-03 | -1.069978E-03 | 3.58169E-04 | -3.23077E-05 | -6.723086E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.521 | mm | 0.0141 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
