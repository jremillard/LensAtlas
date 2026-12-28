# Camera lens, 12 elements, 14.66 mm, f/2.04

- lens: US9753250B2/example-5
- source: US9753250B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.66
- f_number: 2.04
- half_field_deg: 39.98
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 12 elements and 4 aspheric surfaces. The focal length is 14.66 mm at f/2.04,
with a half field of 39.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.985 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4533.348 | 0.8 | 1.51633 / 64.14 | element 1 |
| 2 | 8.07 | 6.89 | air |  |
| 3 | 65.534 | 2.32 | 1.90366 / 31.32 | element 2 |
| 4 | -22.083 | 1.27 | air |  |
| 5 | -16.836 | 0.51 | 1.84666 / 23.78 | element 3 |
| 6 | 43530.778 | 0 | 1.56384 / 60.67 | element 4 |
| 7 | 43530.778 | 1.61 | 1.60738 / 56.81 | element 5 |
| 8 | -111.869 | 0.36 | air |  |
| 9 | 22.373 | 3.6 | 1.58313 / 59.38 | element 6, asphere |
| 10 | -12.096 | 0.52 | air | asphere |
| 11 | infinity | 2.5 | air | stop |
| 12 | -102.66 | 0.4 | 1.51633 / 64.14 | element 7 |
| 13 | 12.65 | 3.6 | air |  |
| 14 | 20.26 | 2.8 | 1.58913 / 61.14 | element 8 |
| 15 | -48.46 | 1.02 | air |  |
| 16 | 1349.848 | 3 | 1.883 / 40.76 | element 9 |
| 17 | -10.987 | 0 | 1.56384 / 60.67 | element 10 |
| 18 | -10.987 | 0.5 | 1.72151 / 29.23 | element 11 |
| 19 | 27.243 | 1.83 | air |  |
| 20 | -376.384 | 1.47 | 1.7432 / 49.34 | element 12, asphere |
| 21 | -32.701 | 9.18 | air | asphere |
| 22 | infinity | 0.65 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.85 | air |  |
| 24 | infinity | 1.9 | 1.5231 / 54.49 |  |
| 25 | infinity | 0.76 | 1.513 / 64.12 |  |
| 26 | infinity | 0.45 | air |  |
| 27 | infinity | 0.8 | 1.507 / 63.38 |  |
| 28 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -7.10709E-05 | -2.19061E-07 | 0 |
| 10 | 0 | 5.3401E-05 | 0 | 0 |
| 20 | 0 | -1.26358E-04 | -2.30931E-08 | -1.03751E-08 |
| 21 | 0 | -5.17782E-05 | -3.61816E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.66 | mm | 0.0586 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.985 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
