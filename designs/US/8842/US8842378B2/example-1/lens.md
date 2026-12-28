# Miniature camera lens, 4 elements, 4.708 mm, f/2.85

- lens: US8842378B2/example-1
- source: US8842378B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.708
- f_number: 2.85
- half_field_deg: 31.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.708 mm at f/2.85, with a half field of 31.38 degrees.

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
- Half field: 31.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.798 | 0.6906 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -4.031 | 0.08 | air | asphere |
| 4 | -2.759 | 0.28 | 1.6142 / 26 | element 2, asphere |
| 5 | -154.385 | 1.0937 | air | asphere |
| 6 | -1.687 | 0.5709 | 1.585 / 29 | element 3, asphere |
| 7 | -2.002 | 0.05 | air | asphere |
| 8 | 1.418 | 0.5241 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 1.211 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 0.9933 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.571017 | -3.342315E-02 | -4.586463E-02 | 2.73E-02 | -4.766587E-02 | 0 | 0 | 0 |
| 3 | -25.20942 | -4.90961E-02 | -5.11966E-02 | 8.254607E-02 | -3.449533E-02 | 0 | 0 | 0 |
| 4 | -0.1059182 | 3.141603E-03 | -2.682348E-02 | -6.913735E-03 | 2.460075E-02 | 3.442312E-02 | 6.872702E-03 | -4.015291E-02 |
| 5 | -48633.59 | -1.262516E-02 | -1.940305E-02 | -3.192435E-02 | 3.606677E-03 | 2.010626E-02 | 1.704966E-02 | -2.626204E-02 |
| 6 | -5.716084 | -9.223254E-02 | -5.833441E-02 | -5.171274E-02 | -7.519929E-02 | -3.126697E-02 | 2.246523E-02 | 1.403221E-02 |
| 7 | 0.9654409 | 2.802955E-02 | -8.131358E-04 | -2.209322E-02 | 2.622822E-03 | 2.621381E-03 | 1.033431E-03 | 5.31906E-04 |
| 8 | -3.500065 | -1.424412E-01 | 3.164511E-02 | 9.201159E-04 | -1.043757E-03 | -5.19996E-05 | 3.130281E-05 | -8.138176E-07 |
| 9 | -3.218878 | -1.319913E-01 | 3.749502E-02 | -5.269001E-03 | -2.571854E-04 | 1.170692E-04 | 4.428978E-06 | -2.562172E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.708 | mm | 0.0188 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
