# Camera lens, 11 elements, 24.5 mm, f/1.45

- lens: US9753250B2/example-15
- source: US9753250B2
- example: Example 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 11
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
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 24.5 mm at f/1.45,
with a half field of 44.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.455 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.321 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 29.302 | 10.64 | air |  |
| 3 | 49.251 | 1.5 | 1.497 / 81.54 | element 2 |
| 4 | 25.239 | 15.65 | air |  |
| 5 | -241.536 | 1.5 | 1.51633 / 64.14 | element 3 |
| 6 | 50.935 | 4.33 | air |  |
| 7 | 46.046 | 7.7 | 2.00069 / 25.46 | element 4 |
| 8 | -1985.913 | 0.2 | air |  |
| 9 | 27.46 | 1.5 | 1.56732 / 42.82 | element 5 |
| 10 | 21.349 | 14.55 | air |  |
| 11 | -81.546 | 1.5 | 1.85478 / 24.8 | element 6 |
| 12 | 27.67 | 10.8 | 1.72916 / 54.68 | element 7 |
| 13 | -77.224 | 0.2 | air |  |
| 14 | 42.618 | 9.1 | 1.72903 / 54.04 | element 8, asphere |
| 15 | -46.941 | 1 | air | asphere |
| 16 | infinity | 4 | air | stop |
| 17 | 167.416 | 1.5 | 1.58313 / 59.38 | element 9, asphere |
| 18 | 27.078 | 13.67 | air | asphere |
| 19 | 45.268 | 8.02 | 1.72916 / 54.68 | element 10, asphere |
| 20 | -34.847 | 0.69 | air | asphere |
| 21 | 427.683 | 1.5 | 1.59551 / 39.24 | element 11 |
| 22 | 28.13 | 22.95 | air |  |
| 23 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -4.49684E-06 | -2.7948E-09 | 3.4298E-12 |
| 15 | 0 | 2.09734E-06 | -3.08647E-09 | 0 |
| 17 | 0 | 6.93315E-06 | -3.11419E-08 | 0 |
| 18 | 0 | 1.03662E-05 | -2.15117E-08 | -5.95705E-11 |
| 19 | 0 | -4.95881E-06 | 7.19135E-09 | -1.10419E-11 |
| 20 | 0 | 7.61929E-06 | -2.45117E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.5 | mm | 0.098 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.455 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
