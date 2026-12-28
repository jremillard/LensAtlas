# Wide-angle lens, 15 elements, 6.15 mm, f/4

- lens: US9958656B2/example-23
- source: US9958656B2
- example: Example 23, TABLE-US-00023 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.15
- f_number: 4
- half_field_deg: 62.12
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 15 elements and 4 aspheric surfaces. The focal length is 6.15 mm at f/4, with a
half field of 62.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.119 | 2 | 1.72916 / 54.68 | element 1 |
| 2 | 21.473 | 5.55 | air |  |
| 3 | 27 | 2 | 1.72916 / 54.68 | element 2 |
| 4 | 16 | 5.05 | air |  |
| 5 | 19.158 | 2 | 1.497 / 81.54 | element 3, asphere |
| 6 | 8.094 | 9.29 | air | asphere |
| 7 | -209.03 | 1.2 | 1.497 / 81.61 | element 4, asphere |
| 8 | 14.558 | 1.25 | air |  |
| 9 | 17.547 | 2.9 | 2.00069 / 25.46 | element 5 |
| 10 | 30 | 17.09 | air |  |
| 11 | 27.294 | 1.69 | 1.83481 / 42.71 | element 6 |
| 12 | 205.914 | 4.96 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 18.621 | 1.6 | 1.74 / 28.3 | element 7 |
| 15 | 35.746 | 0.8 | 1.883 / 40.8 | element 8 |
| 16 | 10.775 | 2.74 | 1.497 / 81.54 | element 9 |
| 17 | -33.141 | 1.28 | air |  |
| 18 | -12.171 | 0.8 | 1.883 / 40.76 | element 10 |
| 19 | 47.647 | 2.39 | 1.497 / 81.54 | element 11 |
| 20 | -19.48 | 0.2 | air |  |
| 21 | 134.532 | 4.44 | 1.497 / 81.54 | element 12 |
| 22 | -13.417 | 0.2 | air |  |
| 23 | 57.986 | 3.43 | 1.43875 / 94.93 | element 13 |
| 24 | -38.09 | 3.5 | air |  |
| 25 | -58.774 | 1 | 1.72903 / 54.04 | element 14 |
| 26 | -340.638 | 2.15 | air | asphere |
| 27 | 64.337 | 3.81 | 1.59201 / 67.02 | element 15 |
| 28 | -47.521 | 14.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -6.46916E-06 | -7.86901E-08 | 0 |
| 6 | -0.892 | -1.54378E-05 | -2.33394E-07 | -2.23616E-09 |
| 7 | 0 | -1.97928E-05 | 1.28669E-07 | -1.04555E-09 |
| 26 | 0 | 3.8389E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.15 | mm | 0.0246 | printed | TABLE-US-00023 or the text next to it |
| ih | image height of the chief ray, magnitude | 62.115 deg | 10.26 | mm | 0.205 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
