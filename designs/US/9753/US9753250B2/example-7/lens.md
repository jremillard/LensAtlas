# Camera lens, 11 elements, 28.17 mm, f/2.04

- lens: US9753250B2/example-7
- source: US9753250B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.17
- f_number: 2.04
- half_field_deg: 38.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 28.17 mm at f/2.04,
with a half field of 38.83 degrees.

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
- Half field: 38.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -135.966 | 1.5 | 1.691 / 54.82 | element 1 |
| 2 | 19.834 | 4.87 | air |  |
| 3 | 93.269 | 4.94 | 1.90043 / 37.37 | element 2 |
| 4 | -29.66 | 0.01 | 1.56384 / 60.67 | element 3 |
| 5 | -29.66 | 1.2 | 1.84666 / 23.78 | element 4 |
| 6 | -137.172 | 10.18 | air |  |
| 7 | 32.241 | 5.99 | 1.61881 / 63.85 | element 5, asphere |
| 8 | -38.246 | 1.5 | air | asphere |
| 9 | infinity | 3.2 | air | stop |
| 10 | 161.931 | 1.1 | 1.58913 / 61.15 | element 6, asphere |
| 11 | 22.435 | 7.13 | air | asphere |
| 12 | 28.145 | 6.89 | 1.497 / 81.54 | element 7 |
| 13 | -30.22 | 0.4 | air |  |
| 14 | 46.461 | 4.4 | 1.83481 / 42.72 | element 8 |
| 15 | -38.227 | 0.01 | 1.56384 / 60.67 | element 9 |
| 16 | -38.227 | 1.2 | 1.69895 / 30.13 | element 10 |
| 17 | 30.923 | 5 | air |  |
| 18 | -36.664 | 1.5 | 1.68893 / 31.16 | element 11, asphere |
| 19 | -13749.954 | 14.49 | air | asphere |
| 20 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.33754E-05 | -2.04623E-08 | -8.38904E-11 |
| 8 | 0 | -6.22098E-06 | -5.89285E-09 | -8.22057E-11 |
| 10 | 0 | -1.13449E-05 | 0 | 0 |
| 11 | 0 | -6.17002E-06 | 0 | 0 |
| 18 | 0 | -3.02421E-05 | 3.56736E-08 | -9.83697E-10 |
| 19 | 0 | 1.69697E-05 | 1.68934E-08 | -1.40806E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.17 | mm | 0.113 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.83 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
