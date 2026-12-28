# Telephoto lens, 15 elements, 134.8 mm, f/3.5

- lens: US12554178B2/example-7
- source: US12554178B2
- example: Numerical Example 7, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.8
- f_number: 3.5
- half_field_deg: 9.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and apparatus having the
same". It has 15 elements and 2 aspheric surfaces. The focal length is 134.8 mm at f/3.5, with a
half field of 9.12 degrees.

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
- Half field: 9.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.285 | 4.47 | 1.497 / 81.5 | element 1 |
| 2 | 175.488 | 0.1 | air |  |
| 3 | 62.007 | 6.53 | 1.497 / 81.5 | element 2 |
| 4 | -102.174 | 1.89 | 1.52918 / 50 | element 3 |
| 5 | 721.22 | 0.2 | air |  |
| 6 | 1038.719 | 1.87 | 1.59134 / 40.1 | element 4 |
| 7 | 33.196 | 6.67 | 1.49643 / 82.3 | element 5 |
| 8 | 219.015 | 2.56 | air |  |
| 9 | infinity | 5.01 | air | stop |
| 10 | -60.57 | 1.91 | 1.51735 / 52.4 | element 6 |
| 11 | -83.862 | 1.93 | air |  |
| 12 | 210.422 | 2.69 | 1.85843 / 39.7 | element 7 |
| 13 | -352.528 | 4.2 | air |  |
| 14 | 56.588 | 3.79 | 1.85935 / 41.5 | element 8 |
| 15 | -197.056 | 0.99 | air |  |
| 16 | -50.29 | 1.54 | 1.497 / 81.5 | element 9, asphere |
| 17 | -75.257 | 2.24 | air | asphere |
| 18 | -93.444 | 2 | 1.60675 / 38.4 | element 10 |
| 19 | 45.839 | 3.08 | air |  |
| 20 | -561.937 | 1.49 | 1.7303 / 54.6 | element 11 |
| 21 | 22.413 | 3.85 | 1.77873 / 26.3 | element 12 |
| 22 | -58.245 | 1.33 | air |  |
| 23 | -60.248 | 1.56 | 1.88984 / 28 | element 13 |
| 24 | 32.866 | 25.14 | air |  |
| 25 | 56.197 | 1.68 | 1.84676 / 23.8 | element 14 |
| 26 | 41.985 | 9.51 | 1.5129 / 79.2 | element 15 |
| 27 | -60.618 | 37.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 5.80635E-05 | -1.95819E-07 | 6.45765E-10 | -1.20488E-12 |
| 17 | 0 | 6.03692E-05 | -1.96058E-07 | 7.21946E-10 | -1.50213E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.8 | mm | 0.539 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.11 | mm | 0.148 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.12 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
