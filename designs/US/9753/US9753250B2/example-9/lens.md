# Camera lens, 10 elements, 28.84 mm, f/2.06

- lens: US9753250B2/example-9
- source: US9753250B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.84
- f_number: 2.06
- half_field_deg: 39.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 10 elements and 6 aspheric surfaces. The focal length is 28.84 mm at f/2.06,
with a half field of 39.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.825 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.464 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 15.079 | 11.7 | air |  |
| 3 | -18 | 1.5 | 1.72903 / 54.04 | element 2, asphere |
| 4 | -37.07 | 0.15 | air | asphere |
| 5 | 72.342 | 6.06 | 1.741 / 52.64 | element 3 |
| 6 | -18.763 | 1.5 | 1.76182 / 26.52 | element 4 |
| 7 | -30.608 | 1.92 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 1158.277 | 3.61 | 1.59282 / 68.63 | element 5 |
| 10 | -28.727 | 5.21 | air |  |
| 11 | 111.677 | 1.2 | 1.58313 / 59.38 | element 6, asphere |
| 12 | 24.32 | 8.81 | air | asphere |
| 13 | 56.848 | 4.96 | 1.59282 / 68.63 | element 7 |
| 14 | -32.483 | 0.15 | air |  |
| 15 | 52.159 | 5.48 | 1.804 / 46.57 | element 8 |
| 16 | -33.581 | 1.5 | 1.68893 / 31.07 | element 9 |
| 17 | 29 | 5.74 | air |  |
| 18 | -34.757 | 1.5 | 1.51633 / 64.14 | element 10, asphere |
| 19 | -106.497 | 13.01 | air | asphere |
| 20 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.7915E-05 | -3.92662E-07 | 8.78688E-10 |
| 4 | 0 | 9.1001E-05 | -3.47701E-07 | 9.13868E-10 |
| 11 | 0 | 3.98566E-06 | -8.87937E-08 | 0 |
| 12 | 0 | 7.36193E-06 | -8.32461E-08 | 0 |
| 18 | 0 | -1.93895E-05 | 0 | 0 |
| 19 | 0 | 2.7584E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.84 | mm | 0.115 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.825 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
