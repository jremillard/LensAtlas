# Optical disc lens or collimator, 2 elements, 2.734 mm, f/2.8

- lens: US7948689B2/example-13
- source: US7948689B2
- example: Example 13, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.734
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The
focal length is 2.734 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1235 | air | 2 in the patent |
| 2 | 0.8851 | 0.6912 | 1.58313 / 59.44 | 3 in the patent, element 1, asphere |
| 3 | 1.5496 | 0.5166 | air | 4 in the patent, asphere |
| 4 | -11.9513 | 1.2579 | 1.58313 / 59.44 | 5 in the patent, element 2, asphere |
| 5 | infinity | 0.4443 | air | 6 in the patent, asphere |
| 6 | infinity | 0.21 | 1.51633 / 64.14 | 7 in the patent |
| 7 | infinity | 0.095 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.19474 | 1.08453E+00 | -2.72337E+00 | 1.12439E+01 | -2.80757E+01 | 2.75378E+01 | 0 | 0 |
| 3 | -0.0363859 | 4.80035E-01 | -1.45994E+00 | 5.11805E+00 | 2.48013E+01 | -1.12173E+02 | 2.56102E+02 | -3.96309E+02 |
| 4 | -49.7023 | -3.75239E-01 | 5.82141E-01 | -3.52798E+00 | 1.15495E+01 | -2.05835E+01 | 1.31934E+01 | -1.31398E+01 |
| 5 | -50 | -4.46853E-02 | -8.45936E-02 | 8.38436E-02 | -4.01029E-02 | -3.45358E-03 | 5.57249E-03 | 1.24055E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 3.88618E+01 | -2.57988E+01 |
| 5 | -1.22247E-03 | 1.32724E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.734 | mm | 0.0109 | printed | lens table of Example 13 in text.md |
| bf | paraxial focus from the last surface with power |  | 0.677 | mm | 0.006 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
