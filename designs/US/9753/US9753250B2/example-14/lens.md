# Wide-angle lens, 12 elements, 23.5 mm, f/1.45

- lens: US9753250B2/example-14
- source: US9753250B2
- example: Example 14, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.5
- f_number: 1.45
- half_field_deg: 45.65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 12 elements and 6 aspheric surfaces. The focal length is 23.5 mm at f/1.45,
with a half field of 45.65 degrees.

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
- Half field: 45.645 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.793 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 28.394 | 12.31 | air |  |
| 3 | 54.669 | 1.5 | 1.497 / 81.54 | element 2 |
| 4 | 26.749 | 11.59 | air |  |
| 5 | 178.267 | 1.5 | 1.51633 / 64.14 | element 3 |
| 6 | 38.553 | 8.91 | air | asphere |
| 7 | 45.656 | 7.34 | 2.00069 / 25.46 | element 4 |
| 8 | 5488.639 | 0.2 | air |  |
| 9 | 29.144 | 1.5 | 1.56732 / 42.82 | element 5 |
| 10 | 22.332 | 13.88 | air |  |
| 11 | -133.442 | 1.5 | 1.85478 / 24.8 | element 6 |
| 12 | 24.687 | 9.52 | 1.72916 / 54.68 | element 7 |
| 13 | -322.375 | 0.2 | air |  |
| 14 | 43.258 | 8.81 | 1.72903 / 54.04 | element 8, asphere |
| 15 | -43.195 | 1 | air | asphere |
| 16 | infinity | 4 | air | stop |
| 17 | 218.632 | 1.5 | 1.58313 / 59.38 | element 9, asphere |
| 18 | 30.962 | 11.12 | air | asphere |
| 19 | 40.906 | 9.13 | 1.72916 / 54.68 | element 10 |
| 20 | -42.17 | 0.2 | air |  |
| 21 | -84.057 | 3 | 1.854 / 40.39 | element 11, asphere |
| 22 | -44.627 | 0.2 | air |  |
| 23 | -112.252 | 1.5 | 1.59551 / 39.24 | element 12 |
| 24 | 28.787 | 22.07 | air |  |
| 25 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -2.98677E-07 | -6.41601E-10 | -1.47571E-12 |
| 14 | 0 | -3.3888E-06 | -8.6021E-10 | 1.09677E-12 |
| 15 | 0 | 3.91843E-06 | -3.44779E-09 | 0 |
| 17 | 0 | 5.48098E-06 | -2.44321E-08 | 0 |
| 18 | 0 | 8.4242E-06 | -2.04555E-08 | -1.28267E-11 |
| 21 | 0 | -1.3154E-05 | 2.68849E-09 | -3.59054E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.5 | mm | 0.094 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.645 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
