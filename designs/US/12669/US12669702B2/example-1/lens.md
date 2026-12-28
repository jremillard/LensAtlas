# Camera lens, 15 elements, 24.36 mm, f/1.44

- lens: US12669702B2/example-1
- source: US12669702B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.36
- f_number: 1.44
- half_field_deg: 41.61
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 15 elements and 2 aspheric surfaces. The focal length is 24.36 mm at f/1.44, with a half
field of 41.61 degrees.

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
- Half field: 41.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 268.127 | 1.2 | 1.618 / 63.4 | element 1 |
| 2 | 25.391 | 10.49 | air |  |
| 3 | -27.729 | 1 | 1.497 / 81.5 | element 2 |
| 4 | 58.394 | 2.18 | air |  |
| 5 | 4572.062 | 10.07 | 1.72916 / 54.7 | element 3 |
| 6 | -20.881 | 1.2 | 1.64769 / 33.8 | element 4 |
| 7 | -52.141 | 0.15 | air |  |
| 8 | 93.762 | 2.47 | 2.0509 / 26.9 | element 5 |
| 9 | -2255.545 | 6.42 | air |  |
| 10 | 50.628 | 3.33 | 1.497 / 81.5 | element 6 |
| 11 | 213.01 | 1 | air |  |
| 12 | 36.449 | 7.37 | 1.497 / 81.5 | element 7 |
| 13 | -86.7 | 0.15 | air |  |
| 14 | 52.111 | 1.3 | 1.77047 / 29.7 | element 8 |
| 15 | 31.825 | 4.8 | air |  |
| 16 | infinity | 6.41 | air | stop |
| 17 | -35.175 | 5.46 | 1.43875 / 94.7 | element 9 |
| 18 | -15.761 | 1 | 1.72047 / 34.7 | element 10 |
| 19 | -108.234 | 0.15 | air |  |
| 20 | 35.518 | 7.83 | 1.497 / 81.5 | element 11 |
| 21 | -28.098 | 0.15 | air |  |
| 22 | -10000 | 3.72 | 1.854 / 40.4 | element 12, asphere |
| 23 | -39.933 | 1 | air | asphere |
| 24 | 53.749 | 1 | 1.72047 / 34.7 | element 13 |
| 25 | 27.162 | 6.72 | air |  |
| 26 | -29.555 | 1 | 1.5927 / 35.3 | element 14 |
| 27 | 35.766 | 6.29 | 2.001 / 29.1 | element 15 |
| 28 | -255.727 | 12.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | -2.6316E-05 | -2.8284E-08 | -1.20483E-10 | 7.73278E-13 |
| 23 | 0 | -5.94014E-06 | -2.2533E-08 | -2.39058E-11 | 5.34837E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.36 | mm | 0.0974 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.61 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 17.8934): the printed height is that without distortion.
