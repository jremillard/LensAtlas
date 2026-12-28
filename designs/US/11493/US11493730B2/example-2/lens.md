# Camera lens, 13 elements, 35 mm, f/1.8

- lens: US11493730B2/example-2
- source: US11493730B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 1.8
- half_field_deg: 31.72
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 35 mm at f/1.8, with a half field of
31.72 degrees.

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
- Half field: 31.72 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.196 | 1.8 | 1.59522 / 67.7 | element 1 |
| 2 | 22.598 | 6.79 | air |  |
| 3 | 36.936 | 7 | 1.71736 / 29.5 | element 2 |
| 4 | -105.598 | 0.1 | air |  |
| 5 | -163.462 | 1.5 | 1.58913 / 61.1 | element 3 |
| 6 | 41.804 | 10.04 | air | asphere |
| 7 | -25.042 | 1.2 | 1.74 / 28.3 | element 4 |
| 8 | 41.533 | 4.77 | 2.001 / 29.1 | element 5 |
| 9 | -37.002 | 0.1 | air |  |
| 10 | -2564.103 | 1.2 | 1.84666 / 23.8 | element 6 |
| 11 | 25.094 | 5.41 | 1.60311 / 60.6 | element 7 |
| 12 | -53.469 | 1.63 | air |  |
| 13 | infinity | 10.73 | air | stop |
| 14 | 35.224 | 8 | 1.7725 / 49.6 | element 8 |
| 15 | -156.614 | 0.5 | air |  |
| 16 | -181.956 | 4.62 | 1.58144 / 40.8 | element 9 |
| 17 | 26.518 | 2.18 | air |  |
| 18 | 43.683 | 4.34 | 2.001 / 29.1 | element 10 |
| 19 | -96.021 | 0.1 | air |  |
| 20 | 100.263 | 1.2 | 1.78472 / 25.7 | element 11 |
| 21 | 31.346 | 0.49 | air |  |
| 22 | 35.404 | 3.55 | 1.43875 / 94.7 | element 12 |
| 23 | 424.174 | 6.23 | air |  |
| 24 | -42.973 | 1.5 | 1.854 / 40.4 | element 13, asphere |
| 25 | -231.103 | 15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 4.0632E-06 | 5.9288E-09 | 2.10954E-11 |
| 24 | 0 | -1.10703E-05 | -6.10583E-09 | -8.7289E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.72 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1888): the printed height is that without distortion.
