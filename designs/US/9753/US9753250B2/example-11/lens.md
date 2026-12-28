# Camera lens, 10 elements, 28.55 mm, f/2.07

- lens: US9753250B2/example-11
- source: US9753250B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.55
- f_number: 2.07
- half_field_deg: 39.77
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 10 elements and 6 aspheric surfaces. The focal length is 28.55 mm at f/2.07,
with a half field of 39.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.775 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.2 | 1.5 | 1.618 / 63.4 | element 1 |
| 2 | 19.064 | 7.68 | air |  |
| 3 | 57.16 | 4.11 | 1.72 / 46.02 | element 2 |
| 4 | -39.245 | 4.53 | air |  |
| 5 | -25.608 | 1.02 | 1.72151 / 29.23 | element 3 |
| 6 | -63.382 | 1.2 | air |  |
| 7 | 33.16 | 6.5 | 1.497 / 81.54 | element 4, asphere |
| 8 | -21.721 | 1 | air | asphere |
| 9 | infinity | 3.5 | air | stop |
| 10 | 146.5 | 0.8 | 1.58313 / 59.38 | element 5, asphere |
| 11 | 23.837 | 8.64 | air | asphere |
| 12 | 34.495 | 6 | 1.497 / 81.54 | element 6 |
| 13 | -36.866 | 0.5 | air |  |
| 14 | 42.624 | 6 | 1.883 / 40.76 | element 7 |
| 15 | -36.668 | 0.01 | 1.56384 / 60.67 | element 8 |
| 16 | -36.668 | 1.5 | 1.6727 / 32.1 | element 9 |
| 17 | 24.456 | 5.43 | air |  |
| 18 | -49.051 | 1.7 | 1.8061 / 40.92 | element 10, asphere |
| 19 | -310.884 | 13.84 | air | asphere |
| 20 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.10828E-05 | 4.72533E-09 | -5.22571E-11 |
| 8 | 0 | 1.71078E-05 | 0 | 0 |
| 10 | 0 | -4.69699E-06 | 0 | 0 |
| 11 | 0 | -3.1667E-06 | 1.80213E-08 | 0 |
| 18 | 0 | -2.66136E-05 | 2.09149E-08 | -4.32236E-10 |
| 19 | 0 | 4.54112E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.55 | mm | 0.114 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.775 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
