# Camera lens, 15 elements, 49 mm, f/1.42

- lens: US10254509B2/example-6
- source: US10254509B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49
- f_number: 1.42
- half_field_deg: 23.94
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Image pickup lens". It has 15 elements and 7
aspheric surfaces. The focal length is 49 mm at f/1.42, with a half field of 23.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.403 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 26.375 | 6.44 | air |  |
| 3 | 69.523 | 9.73 | 1.9027 / 31 | element 2, asphere |
| 4 | -40.415 | 1.5 | 1.64769 / 33.79 | element 3 |
| 5 | 45.894 | 9.49 | air |  |
| 6 | -28.902 | 1.5 | 1.85025 / 30.05 | element 4 |
| 7 | -125.558 | 0.2 | air |  |
| 8 | 464.82 | 8.41 | 1.64 / 60.08 | element 5 |
| 9 | -45.289 | 0.2 | air |  |
| 10 | 174.291 | 9.52 | 1.76802 / 49.24 | element 6, asphere |
| 11 | -47.045 | 2 | air | asphere |
| 12 | infinity | 5.07 | air | stop |
| 13 | -72.649 | 9.09 | 1.59522 / 67.74 | element 7 |
| 14 | -29.2 | 1.5 | 1.85025 / 30.05 | element 8 |
| 15 | -40.583 | 0.2 | air |  |
| 16 | 258.933 | 1.5 | 1.53071 / 55.69 | element 9, asphere |
| 17 | 36.994 | 7.66 | air | asphere |
| 18 | 35.212 | 7.52 | 1.53071 / 55.69 | element 10, asphere |
| 19 | 476.165 | 2 | air | asphere |
| 20 | 181.025 | 3.77 | 1.497 / 81.61 | element 11 |
| 21 | -231.435 | 0.2 | air |  |
| 22 | 66.257 | 1.5 | 1.68893 / 31.07 | element 12 |
| 23 | 28.644 | 11.34 | air |  |
| 24 | 90.928 | 5.69 | 1.95375 / 32.32 | element 13 |
| 25 | -110.768 | 1.5 | 1.71736 / 29.52 | element 14 |
| 26 | -531.786 | 7.39 | air |  |
| 27 | -45.755 | 1.5 | 1.68893 / 31.07 | element 15 |
| 28 | -150.687 | 13.06 | air |  |
| 29 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -9.83703E-07 | -7.01762E-10 | 3.48327E-13 |
| 10 | 0 | -1.27462E-06 | -2.08875E-10 | 0 |
| 11 | 0 | 1.59973E-06 | 4.23743E-10 | -7.2546E-13 |
| 16 | 0 | -5.36285E-07 | 4.89507E-11 | 0 |
| 17 | 0 | 1.97279E-06 | -2.83623E-09 | 5.23346E-13 |
| 18 | 0 | -4.43462E-07 | -2.30233E-09 | 0 |
| 19 | 0 | -3.28438E-06 | 2.01483E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49 | mm | 0.196 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.94 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
