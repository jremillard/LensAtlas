# Camera lens, 12 elements, 35.88 mm, f/1.45

- lens: US9541746B2/example-2
- source: US9541746B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.88
- f_number: 1.45
- half_field_deg: 31.09
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 12 elements and 3 aspheric surfaces. The focal length is 35.88 mm at
f/1.45, with a half field of 31.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 457.618 | 2.5 | 1.48749 / 70.2 | element 1 |
| 2 | 29.672 | 13.41 | air |  |
| 3 | -158.058 | 5.41 | 1.85478 / 24.8 | element 2 |
| 4 | -50.08 | 6.07 | air |  |
| 5 | -31.714 | 1.9 | 1.84666 / 23.9 | element 3 |
| 6 | -430.754 | 0.2 | air |  |
| 7 | 273.371 | 5.58 | 1.804 / 46.6 | element 4, asphere |
| 8 | -48.37 | 0.2 | air |  |
| 9 | 72.914 | 8.05 | 1.59282 / 68.6 | element 5 |
| 10 | -41.408 | 1 | air |  |
| 11 | 173.58 | 3.02 | 1.80809 / 22.8 | element 6 |
| 12 | -118.732 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 37.794 | 11.93 | air | asphere |
| 14 | infinity | 0.8 | air | stop |
| 15 | 68.19 | 5.3 | 1.883 / 40.8 | element 8 |
| 16 | -68.441 | 0.2 | air |  |
| 17 | -202.162 | 1.3 | 1.51742 / 52.4 | element 9 |
| 18 | 26.334 | 8.05 | air |  |
| 19 | -20.076 | 1.5 | 1.80809 / 22.8 | element 10 |
| 20 | 148.582 | 6.08 | 1.804 / 46.6 | element 11 |
| 21 | -31.858 | 0.15 | air |  |
| 22 | -1146.274 | 5.77 | 1.854 / 40.4 | element 12 |
| 23 | -33.068 | 38.09 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -5.33449E-06 | -4.93317E-09 | 2.6905E-11 | -7.23479E-14 | 5.90834E-17 |
| 13 | 0 | 2.06653E-06 | 6.39602E-09 | -4.30461E-11 | 2.02219E-13 | -3.25094E-16 |
| 23 | 0 | 3.42517E-06 | -5.40713E-09 | 3.19229E-11 | -7.28895E-14 | 6.22738E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.88 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.09 | mm | 0.152 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.09 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1534): the printed height is that without distortion.
