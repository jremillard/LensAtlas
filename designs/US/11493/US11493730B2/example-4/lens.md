# Camera lens, 15 elements, 24 mm, f/1.8

- lens: US11493730B2/example-4
- source: US11493730B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 1.8
- half_field_deg: 42.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus". It
has 15 elements and 2 aspheric surfaces. The focal length is 24 mm at f/1.8, with a half field of
42.03 degrees.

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
- Half field: 42.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.958 | 1.5 | 1.883 / 40.8 | element 1 |
| 2 | 22.723 | 5.76 | air |  |
| 3 | 52.959 | 1.5 | 1.497 / 81.5 | element 2 |
| 4 | 19.543 | 14.68 | air |  |
| 5 | 48.716 | 4.57 | 2.0033 / 28.3 | element 3 |
| 6 | -69.781 | 0.1 | air |  |
| 7 | -146.982 | 1.5 | 1.58913 / 61.1 | element 4 |
| 8 | 46.911 | 7.11 | air | asphere |
| 9 | -29.095 | 1.5 | 1.7552 / 27.5 | element 5 |
| 10 | 32.057 | 6.86 | 1.883 / 40.8 | element 6 |
| 11 | -29.489 | 0.57 | air |  |
| 12 | 58.814 | 1.5 | 1.834 / 37.2 | element 7 |
| 13 | 18.364 | 5.5 | 1.51633 / 64.1 | element 8 |
| 14 | -450.458 | 0.5 | air |  |
| 15 | infinity | 9.72 | air | stop |
| 16 | 33.339 | 1.8 | 1.755 / 52.3 | element 9 |
| 17 | 54.878 | 0.1 | air |  |
| 18 | 29.277 | 7.18 | 1.497 / 81.5 | element 10 |
| 19 | -241.601 | 0.5 | air |  |
| 20 | 67.831 | 1.5 | 1.90525 / 35 | element 11 |
| 21 | 21.669 | 4.99 | air |  |
| 22 | 34.537 | 6.51 | 1.8 / 29.8 | element 12 |
| 23 | -40.87 | 0.15 | air |  |
| 24 | -77.991 | 1.5 | 1.8081 / 22.8 | element 13 |
| 25 | 52.95 | 0.42 | air |  |
| 26 | 64.506 | 2.14 | 1.43875 / 94.7 | element 14 |
| 27 | 299.876 | 3.79 | air |  |
| 28 | -69.528 | 1.5 | 1.854 / 40.4 | element 15, asphere |
| 29 | -231.103 | 15.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 6.49747E-06 | 1.22446E-08 | 6.29862E-11 |
| 28 | 0 | -2.21865E-05 | -3.07822E-08 | -1.01299E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.03 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1928): the printed height is that without distortion.
