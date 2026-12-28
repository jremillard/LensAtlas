# Wide-angle lens, 4 elements, 0.22 mm, f/2.79

- lens: US12392998B2/example-6
- source: US12392998B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.22
- f_number: 2.79
- half_field_deg: 59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 0.22 mm at f/2.79, with a
half field of 59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.025 | 1.5229 / 50.3 | element 1 |
| 3 | 0.0953 | 0.116 | air | asphere |
| 4 | 0.1641 | 0.089 | 1.59 / 31 | element 2, asphere |
| 5 | infinity | 0.102 | 1.5168 / 64.2 |  |
| 6 | infinity | 0.102 | 1.5168 / 64.2 |  |
| 7 | infinity | 0.03 | 1.633 / 23.3 | element 3, stop |
| 8 | 0.0901 | 0.11 | 1.69 / 35 | element 4, asphere |
| 9 | -0.3208 | 0.048 | air | asphere |
| 10 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -2.5123 | 1.50191E+02 | -5.41471E+03 | 8.59473E+04 | 2.08109E+06 | -6.15035E+07 |
| 4 | -2.57106 | 3.13721E+01 | 5.22013E+02 | -1.34901E+05 | 7.80377E+06 | -1.52685E+08 |
| 8 | -0.318691 | -1.97315E+02 | -1.82279E+03 | -1.67855E+06 | 2.82214E+08 | -2.05717E+10 |
| 9 | 5.11486 | 5.54827E+01 | -2.90091E+03 | 5.31654E+05 | -3.70522E+07 | 1.24796E+09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.22 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.0 deg | 0.28 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
