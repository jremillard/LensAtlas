# Camera lens, 15 elements, 10 mm, f/2.5

- lens: US9405108B2/example-3
- source: US9405108B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements and one aspheric surface. The focal length is 10 mm at f/2.5,
with a half field of 31.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.4548 | 5.139 | 1.62299 / 58.16 | element 1 |
| 2 | 449.9823 | 0.053 | air |  |
| 3 | 33.6464 | 1.073 | 1.618 / 63.33 | element 2 |
| 4 | 16.942 | 6.722 | air |  |
| 5 | -96.1192 | 0.858 | 1.8 / 29.84 | element 3 |
| 6 | 28.6256 | 21.069 | air |  |
| 7 | -61.4227 | 2.148 | 1.618 / 63.33 | element 4 |
| 8 | 40.3354 | 8.47 | air |  |
| 9 | -90.4267 | 2.148 | 1.6134 / 44.27 | element 5 |
| 10 | -26.191 | 16.083 | air |  |
| 11 | 23.6952 | 2.49 | 1.62004 / 36.26 | element 6 |
| 12 | 145.1646 | 0 | air |  |
| 13 | 22.5174 | 0.805 | 1.497 / 81.54 | element 7 |
| 14 | 16.1394 | 24.258 | air |  |
| 15 | infinity | 7.381 | air | stop |
| 16 | 115.8703 | 3.752 | 1.497 / 81.54 | element 8 |
| 17 | -14.833 | 0.054 | air |  |
| 18 | -14.8044 | 1.611 | 1.84501 / 43.5 | element 9 |
| 19 | -20.776 | 0.268 | air |  |
| 20 | 24.8007 | 0.268 | 1.52771 / 41.85 | element 10, asphere |
| 21 | 35.174 | 0.536 | 1.84499 / 39.4 | element 11 |
| 22 | 18.1974 | 2.746 | air |  |
| 23 | -11.8592 | 1.617 | 1.82521 / 45.48 | element 12 |
| 24 | 40.1636 | 3.549 | 1.497 / 81.54 | element 13 |
| 25 | -18.0499 | 0.591 | air |  |
| 26 | 131.9405 | 4.852 | 1.497 / 81.54 | element 14 |
| 27 | -16.1881 | 0.269 | air |  |
| 28 | 35.7619 | 2.975 | 1.497 / 81.54 | element 15 |
| 29 | -97.0667 | 9.663 | air |  |
| 30 | infinity | 37.576 | 1.51633 / 64.14 |  |
| 31 | infinity | 1.61 | 1.50847 / 61.19 |  |
| 32 | infinity | 0.004451 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -4.0102846 | 2.4570443E-05 | -1.406127E-07 | 1.1295324E-09 | -2.1103229E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.4 deg | 6.0389 | mm | 0.121 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
