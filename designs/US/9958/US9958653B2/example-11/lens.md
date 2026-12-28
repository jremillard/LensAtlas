# Wide-angle lens, 14 elements, 12.22 mm, f/1.28

- lens: US9958653B2/example-11
- source: US9958653B2
- example: Example 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.22
- f_number: 1.28
- half_field_deg: 46.23
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical
apparatus including the same". It has 14 elements and 5 aspheric surfaces. The focal length is 12.22
mm at f/1.28, with a half field of 46.23 degrees.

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
- Half field: 46.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.643 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 18.906 | 6.89 | air |  |
| 3 | 34.644 | 1.5 | 1.497 / 81.61 | element 2 |
| 4 | 14.8 | 5.23 | air |  |
| 5 | 17.187 | 1.5 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 11.161 | 2.41 | air | asphere |
| 7 | 23.928 | 8.36 | 2.001 / 29.13 | element 4 |
| 8 | -30.498 | 1 | 1.54814 / 45.79 | element 5 |
| 9 | 17.47 | 7.52 | air |  |
| 10 | -24.084 | 1.2 | 1.85478 / 24.8 | element 6 |
| 11 | 20.703 | 5.93 | 1.72 / 43.69 | element 7 |
| 12 | -37.961 | 0.8 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 54.341 | 5.44 | 1.91082 / 35.25 | element 8 |
| 15 | -30.412 | 0.4 | air |  |
| 16 | 39.754 | 7.01 | 1.497 / 81.61 | element 9 |
| 17 | -19.594 | 1.2 | 2.001 / 29.13 | element 10 |
| 18 | -38.465 | 2.4 | air |  |
| 19 | 414.161 | 1 | 1.90366 / 31.32 | element 11, asphere |
| 20 | 18 | 2.3 | 1.85478 / 24.8 | element 12 |
| 21 | 25.94 | 6.12 | air |  |
| 22 | 33.842 | 6.35 | 1.6935 / 53.21 | element 13, asphere |
| 23 | -18.468 | 0.4 | air | asphere |
| 24 | -276.994 | 2 | 1.8 / 29.84 | element 14 |
| 25 | 85.548 | 11.94 | air |  |
| 26 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -8.57246E-05 | -1.03782E-08 | -1.94414E-10 |
| 6 | -0.692 | -7.83164E-05 | -1.21507E-07 | 1.9634E-10 |
| 19 | 0 | -1.55962E-05 | -6.30133E-09 | 2.61539E-10 |
| 22 | 0 | -5.62796E-06 | 9.16059E-09 | 8.83497E-11 |
| 23 | 0 | 4.94331E-05 | -6.53931E-08 | 4.43411E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.22 | mm | 0.0489 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.23 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
