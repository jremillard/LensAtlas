# Miniature camera lens, 2 elements, 2.734 mm, f/2.8

- lens: US7948689B2/example-13
- source: US7948689B2
- example: Example 13, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.734
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.734 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.1235 | air |  |
| 3 | 0.8851 | 0.6912 | 1.58313 / 59.44 | element 1, asphere |
| 4 | 1.5496 | 0.5166 | air | asphere |
| 5 | -11.9513 | 1.2579 | 1.58313 / 59.44 | element 2, asphere |
| 6 | infinity | 0.4443 | air | asphere |
| 7 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.19474 | 1.08453E+00 | -2.72337E+00 | 1.12439E+01 | -2.80757E+01 | 2.75378E+01 | 0 | 0 |
| 4 | -0.0363859 | 4.80035E-01 | -1.45994E+00 | 5.11805E+00 | 2.48013E+01 | -1.12173E+02 | 2.56102E+02 | -3.96309E+02 |
| 5 | -49.7023 | -3.75239E-01 | 5.82141E-01 | -3.52798E+00 | 1.15495E+01 | -2.05835E+01 | 1.31934E+01 | -1.31398E+01 |
| 6 | -50 | -4.46853E-02 | -8.45936E-02 | 8.38436E-02 | -4.01029E-02 | -3.45358E-03 | 5.57249E-03 | 1.24055E-03 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 3.88618E+01 | -2.57988E+01 |
| 6 | -1.22247E-03 | 1.32724E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.734 | mm | 0.0109 | printed | lens table of Example 13 in text.md |
| bf | paraxial image distance from the last surface |  | 0.095 | mm | 0.0904 | printed | last thickness of table 13 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.559 | mm | 0.0102 | printed | table 13 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -20.495 | mm | 0.082 | printed | table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- As printed, the lens is sharp up to about 24 degrees. At the edge of the field the terms of
  surface 6 no longer cancel. The opposite sign of its A16 would make the whole field sharp, but A14
  = 0 would do so nearly as well, so nothing is changed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
