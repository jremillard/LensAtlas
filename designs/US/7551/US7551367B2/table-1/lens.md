# Camera lens, 10 elements, 24.7 mm, f/1.44

- lens: US7551367B2/table-1
- source: US7551367B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.7
- f_number: 1.44
- half_field_deg: 41.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, optical apparatus and method
for focusing". It has 10 elements and 2 aspheric surfaces. The focal length is 24.7 mm at f/1.44,
with a half field of 41.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.241 | 2.8 | 1.772499 / 49.6 | element 1 |
| 2 | 29 | 6.93 | air | asphere |
| 3 | 89.022 | 2.3 | 1.754998 / 52.32 | element 2 |
| 4 | 32 | 7.5 | air |  |
| 5 | 67.193 | 5.56 | 1.901355 / 31.55 | element 3 |
| 6 | -183.632 | 4.34 | air |  |
| 7 | infinity | 0.72 | air |  |
| 8 | 50.462 | 1.7 | 1.729157 / 54.68 | element 4 |
| 9 | 31.529 | 8.36 | air |  |
| 10 | infinity | -1 | air |  |
| 11 | 29.731 | 7.37 | 1.804 / 46.57 | element 5 |
| 12 | -91.413 | 0.2 | air |  |
| 13 | -4167.443 | 1.89 | 1.717362 / 29.52 | element 6 |
| 14 | 40.421 | 9.42 | air |  |
| 15 | infinity | 8.18 | air | stop |
| 16 | -16.352 | 1.5 | 1.805181 / 25.46 | element 7 |
| 17 | -1456.241 | 3.01 | 1.816 / 46.62 | element 8 |
| 18 | -40.911 | 0.15 | air | asphere |
| 19 | -250.388 | 6.5 | 1.618 / 63.33 | element 9 |
| 20 | -24.683 | 0.15 | air |  |
| 21 | -133.591 | 5.5 | 1.772499 / 49.6 | element 10 |
| 22 | -30.008 | 38.493863 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.0744 | -2.026E-06 | -2.592E-09 | 1.22E-12 | -4.405E-15 | 0 |
| 18 | -0.086 | 1.969E-05 | 9.863E-09 | 2.937E-11 | -3.136E-13 | 4.395E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.7 | mm | 0.0988 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.5 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.17 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1627): the printed height is that without distortion.
