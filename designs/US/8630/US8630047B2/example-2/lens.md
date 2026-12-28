# Miniature camera lens, 3 elements, 2.84 mm, f/2.9

- lens: US8630047B2/example-2
- source: US8630047B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.84
- f_number: 2.9
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.84 mm at f/2.9, with a half field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop |
| 2 | 1.044 | 0.493 | 1.525 / 56 | element 1, asphere |
| 3 | 5.516 | 0.459 | air | asphere |
| 4 | -1.873 | 0.285 | 1.6142 / 26 | element 2, asphere |
| 5 | 400 | 0.215 | air | asphere |
| 6 | 1.385 | 0.944 | 1.525 / 56 | element 3, asphere |
| 7 | 2.189 | 0.3 | air | asphere |
| 8 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 9 | infinity | 0.347 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.309E-02 | -2.848E-01 | 9.845E-01 | -1.557E+00 | 0 | 0 | 0 |
| 3 | 0 | 5.838E-02 | -8.978E-01 | 2.578E+00 | -3.913E+00 | 0 | 0 | 0 |
| 4 | 0 | -6.303E-01 | 1.125E-01 | 1.378E+01 | -7.863E+01 | 1.811E+02 | -1.588E+02 | 0 |
| 5 | 0 | -1.265E+00 | 3.276E+00 | -2.877E+00 | -4.312E+00 | 1.396E+01 | -9.223E+00 | 0 |
| 6 | -16.25 | -4.316E-01 | 1.787E-01 | 7.797E-02 | -1.609E-04 | -2.866E-01 | -1.022E-02 | 2.027E-01 |
| 7 | 0.6889 | -2.528E-01 | 6.7E-02 | -1.538E-02 | -9.951E-03 | 2.211E-03 | 2.013E-03 | -8.866E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
