# Miniature camera lens, 4 elements, 2.49 mm, f/2

- lens: US11754807B2/example-2
- source: US11754807B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.49
- f_number: 2
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 4
elements and 8 aspheric surfaces. The focal length is 2.49 mm at f/2, with a half field of 39.2
degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.4362 | 0.3869 | 1.544 / 55.93 | element 1, asphere |
| 3 | 8.4895 | 0.3501 | air | asphere |
| 4 | -8.4935 | 0.348 | 1.671 / 19.24 | element 2, asphere |
| 5 | 6.5818 | 0.2047 | air | asphere |
| 6 | -5.1494 | 0.6941 | 1.535 / 55.69 | element 3, asphere |
| 7 | -0.6575 | 0.0382 | air | asphere |
| 8 | 2.4157 | 0.4273 | 1.535 / 55.69 | element 4, asphere |
| 9 | 0.5816 | 0.4 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.4887 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6083119 | 2.736335E-01 | -6.479182E+00 | 7.948164E+01 | -6.120656E+02 | 2.998906E+03 | -9.416302E+03 | 1.833274E+04 |
| 3 | -0.02356106 | -1.279459E-01 | -1.730705E+00 | 2.205103E+01 | -1.897268E+02 | 9.702521E+02 | -3.039543E+03 | 5.689591E+03 |
| 4 | 6.726057 | -6.511023E-01 | 3.799502E+00 | -4.374215E+01 | 3.006793E+02 | -1.332588E+03 | 3.764024E+03 | -6.500155E+03 |
| 5 | 47.53408 | -2.602159E-01 | -5.382183E-01 | 7.09183E+00 | -4.26191E+01 | 1.459654E+02 | -3.072272E+02 | 3.969777E+02 |
| 6 | 1.708454 | 8.126334E-02 | -3.971399E-01 | 2.167388E+00 | -5.423063E+00 | 6.548075E+00 | -3.063635E+00 | -5.335051E-01 |
| 7 | -6.29396 | -1.259868E+00 | 5.52114E+00 | -1.809949E+01 | 4.232143E+01 | -6.620858E+01 | 6.789421E+01 | -4.360956E+01 |
| 8 | 0.2117546 | -5.486238E-01 | 7.200783E-01 | -6.926012E-01 | 4.741539E-01 | -2.387909E-01 | 1.060233E-01 | -4.253465E-02 |
| 9 | -4.286504 | -2.791426E-01 | 3.789363E-01 | -4.070574E-01 | 3.165104E-01 | -1.737037E-01 | 6.46325E-02 | -1.530673E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.016711E+04 | 9.577422E+03 |
| 3 | -5.829291E+03 | 2.510927E+03 |
| 4 | 6.277734E+03 | -2.602881E+03 |
| 5 | -2.885133E+02 | 9.036005E+01 |
| 6 | 6.358798E-01 | 0 |
| 7 | 1.581305E+01 | -2.45877E+00 |
| 8 | 1.130099E-02 | -1.295854E-03 |
| 9 | 2.061684E-03 | -1.196326E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.49 | mm | 0.00996 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.2 deg | 2.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
