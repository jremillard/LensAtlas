# Camera lens, 12 elements, 34.52 mm, f/1.45

- lens: US9541746B2/example-4
- source: US9541746B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.52
- f_number: 1.45
- half_field_deg: 32.08
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 12 elements and 3 aspheric surfaces. The focal length is 34.52 mm at
f/1.45, with a half field of 32.08 degrees.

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
- Half field: 32.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.257 | 2.5 | 1.60311 / 60.6 | element 1 |
| 2 | 29.841 | 12.15 | air |  |
| 3 | -114.42 | 5.37 | 1.80809 / 22.8 | element 2 |
| 4 | -45.348 | 5.4 | air |  |
| 5 | -29.72 | 1.9 | 1.84666 / 23.9 | element 3 |
| 6 | -198.7 | 0.2 | air |  |
| 7 | 395.858 | 6.27 | 1.7725 / 49.6 | element 4, asphere |
| 8 | -44.965 | 0.2 | air |  |
| 9 | 89.406 | 7.76 | 1.59282 / 68.6 | element 5 |
| 10 | -39.682 | 0.99 | air |  |
| 11 | 97.742 | 2.92 | 1.80809 / 22.8 | element 6 |
| 12 | -306.412 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 37.061 | 13.64 | air | asphere |
| 14 | infinity | 0.8 | air | stop |
| 15 | 87.658 | 5.04 | 1.883 / 40.8 | element 8 |
| 16 | -61.193 | 0.2 | air |  |
| 17 | -189.674 | 1.3 | 1.51742 / 52.4 | element 9 |
| 18 | 26.623 | 8.08 | air |  |
| 19 | -19.274 | 1.5 | 1.80809 / 22.8 | element 10 |
| 20 | 118.62 | 5.76 | 1.804 / 46.6 | element 11 |
| 21 | -34.387 | 0.15 | air |  |
| 22 | 1953.952 | 6.42 | 1.854 / 40.4 | element 12 |
| 23 | -30.384 | 38.09 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -6.64404E-06 | -3.95749E-09 | 2.22647E-11 | -5.40424E-14 | 3.38934E-17 |
| 13 | 0 | 1.27812E-06 | 4.18855E-09 | -3.3897E-11 | 1.54483E-13 | -2.47188E-16 |
| 23 | 0 | 4.58651E-06 | -3.68361E-09 | 2.91151E-11 | -6.69207E-14 | 6.66843E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.52 | mm | 0.138 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.09 | mm | 0.152 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.08 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1655): the printed height is that without distortion.
