# Wide-angle lens, 4 elements, 0.188 mm, f/2.8

- lens: US12392998B2/example-7
- source: US12392998B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.188
- f_number: 2.8
- half_field_deg: 59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 0.188 mm at f/2.8, with a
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
| 2 | infinity | 0.041 | 1.5229 / 50.3 | element 1 |
| 3 | 0.2465 | 0.05 | 1.63 / 24 | element 2, asphere |
| 4 | 0.1028 | 0.08 | air | asphere |
| 5 | 0.1425 | 0.064 | 1.59 / 31 | element 3, asphere |
| 6 | infinity | 0.102 | 1.5168 / 64.2 |  |
| 7 | infinity | 0.102 | 1.5168 / 64.2 | stop |
| 8 | infinity | 0.07 | 1.5229 / 50.3 | element 4 |
| 9 | -0.1428 | 0.009 | air | asphere |
| 10 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.254 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.0461324 | 3.75925E+02 | -1.37514E+04 | 5.67395E+05 | -3.42776E+07 | 5.79769E+08 |
| 4 | -2.18853 | 2.16476E+02 | -1.68891E+04 | 3.8122E+05 | 8.71747E+05 | -1.48286E+08 |
| 5 | -9.4232 | 2.98735E+02 | -4.17697E+04 | 3.28692E+06 | -1.67034E+08 | 3.76355E+09 |
| 9 | 0.0835618 | 1.00261E+02 | -5.63149E+03 | 1.08499E+06 | -6.72626E+07 | 1.96066E+09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.188 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.0 deg | 0.28 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
