# Camera lens, 15 elements, 28 mm, f/1.8

- lens: US11493730B2/example-3
- source: US11493730B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 1.8
- half_field_deg: 37.69
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus". It
has 15 elements and 2 aspheric surfaces. The focal length is 28 mm at f/1.8, with a half field of
37.69 degrees.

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
- Half field: 37.69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.059 | 1.5 | 1.83481 / 42.7 | element 1 |
| 2 | 18.734 | 6.57 | air |  |
| 3 | 143.57 | 3.72 | 1.80518 / 25.4 | element 2 |
| 4 | -51.393 | 0.1 | air |  |
| 5 | -56.075 | 1.35 | 1.58913 / 61.1 | element 3 |
| 6 | 65.386 | 11.39 | air | asphere |
| 7 | 180.217 | 6.16 | 1.755 / 52.3 | element 4 |
| 8 | -19.511 | 1.2 | 1.51742 / 52.4 | element 5 |
| 9 | -162.37 | 2.31 | air |  |
| 10 | 40.195 | 1.2 | 1.84666 / 23.8 | element 6 |
| 11 | 19.211 | 3.91 | 1.51823 / 58.9 | element 7 |
| 12 | 53.641 | 1.89 | air |  |
| 13 | infinity | 8.26 | air | stop |
| 14 | 28.338 | 4.96 | 1.83481 / 42.7 | element 8 |
| 15 | -100.526 | 0.5 | air |  |
| 16 | -174.847 | 2.22 | 1.755 / 52.3 | element 9 |
| 17 | -46.525 | 0.33 | air |  |
| 18 | -40.822 | 1.2 | 1.68893 / 31.1 | element 10 |
| 19 | 22.046 | 4.85 | air |  |
| 20 | 42.3 | 4.16 | 1.84666 / 23.8 | element 11 |
| 21 | -83.103 | 0.1 | air |  |
| 22 | 36.525 | 1.2 | 2.001 / 29.1 | element 12 |
| 23 | 21.48 | 0.1 | air |  |
| 24 | 20.944 | 7.54 | 1.43875 / 94.7 | element 13 |
| 25 | -42.909 | 0.1 | air |  |
| 26 | -409.522 | 1.2 | 1.84666 / 23.8 | element 14 |
| 27 | 110.006 | 4.93 | air |  |
| 28 | -26.949 | 1.2 | 1.854 / 40.4 | element 15, asphere |
| 29 | -83.777 | 15.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 8.71643E-06 | 4.80876E-09 | 5.73527E-11 |
| 28 | 0 | -1.76678E-05 | -1.00929E-08 | -7.53781E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.69 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `ih` (calculated 21.2006): the printed height is that without distortion.
