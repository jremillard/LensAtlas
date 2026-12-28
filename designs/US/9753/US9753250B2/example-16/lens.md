# Camera lens, 12 elements, 24.5 mm, f/1.45

- lens: US9753250B2/example-16
- source: US9753250B2
- example: Example 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.5
- f_number: 1.45
- half_field_deg: 44.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 12 elements and 6 aspheric surfaces. The focal length is 24.5 mm at f/1.45,
with a half field of 44.45 degrees.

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
- Half field: 44.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.863 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 27.935 | 9.26 | air |  |
| 3 | 42.259 | 1.5 | 1.497 / 81.54 | element 2 |
| 4 | 22.174 | 15.55 | air |  |
| 5 | -426.758 | 1.5 | 1.51633 / 64.14 | element 3 |
| 6 | 41.883 | 6.68 | 2.00069 / 25.46 | element 4 |
| 7 | 1318.081 | 0.2 | air |  |
| 8 | 29.655 | 1.5 | 1.60562 / 43.7 | element 5 |
| 9 | 21.775 | 9.9 | air |  |
| 10 | -88.475 | 1.5 | 1.85478 / 24.8 | element 6 |
| 11 | 29.561 | 10.35 | 1.72916 / 54.68 | element 7 |
| 12 | -73.426 | 1.67 | air |  |
| 13 | 49.889 | 9.59 | 1.72903 / 54.04 | element 8, asphere |
| 14 | -39.569 | 1 | air | asphere |
| 15 | infinity | 4 | air | stop |
| 16 | 239.542 | 1.5 | 1.58313 / 59.38 | element 9, asphere |
| 17 | 29.798 | 15.27 | air | asphere |
| 18 | 48.91 | 8.34 | 1.72916 / 54.68 | element 10, asphere |
| 19 | -32.801 | 0.2 | air | asphere |
| 20 | -1003.642 | 4.99 | 1.72916 / 54.68 | element 11 |
| 21 | -39.24 | 1.5 | 1.6398 / 34.46 | element 12 |
| 22 | 31.117 | 19.5 | air |  |
| 23 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -5.28496E-06 | -4.77651E-09 | 6.32884E-12 |
| 14 | 0 | 4.57769E-07 | -3.11361E-09 | -3.02206E-13 |
| 16 | 0 | 8.8065E-06 | -3.52603E-08 | 0 |
| 17 | 0 | 1.2347E-05 | -2.56948E-08 | -5.18706E-11 |
| 18 | 0 | -5.97175E-06 | 1.94629E-09 | 3.92263E-12 |
| 19 | 0 | 8.71036E-06 | -8.34299E-09 | 1.51616E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.5 | mm | 0.098 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.45 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
