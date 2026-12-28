# Camera lens, 6 elements, 4.418 mm, f/2.4

- lens: US7432974B2/table-3
- source: US7432974B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.418
- f_number: 2.4
- half_field_deg: 40.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Image pickup device and image pickup optical
system". It has 6 elements and 2 aspheric surfaces. The focal length is 4.418 mm at f/2.4, with a
half field of 40.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.255 | 0.9 | 1.60311 / 60.64 | element 1 |
| 2 | 7.0317 | 1 | air |  |
| 3 | 12 | 0.8 | 1.56384 / 60.67 | element 2, asphere |
| 4 | 4.9103 | 4.6372 | air |  |
| 5 | 7.9159 | 1.1424 | 1.84666 / 23.78 | element 3 |
| 6 | infinity | 0.5 | air |  |
| 7 | infinity | 1.8751 | air | stop |
| 8 | -3.7652 | 1 | 1.80518 / 25.42 | element 4 |
| 9 | 8.7546 | 2.1667 | 1.72916 / 54.68 | element 5 |
| 10 | -4.8805 | 0.15 | air |  |
| 11 | 10.0186 | 2.2298 | 1.56384 / 60.67 | element 6, asphere |
| 12 | -8.4667 | 2.3588 | air |  |
| 13 | infinity | 1.9 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.2 | air |  |
| 16 | infinity | 0.75 | 1.48749 / 70.23 |  |
| 17 | infinity | 1.22 | air |  |
| 18 | infinity | -0 | 1.61541 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.1698E-04 | 6.1083E-05 | -4.6332E-06 | -1.4286E-07 |
| 11 | 0 | -1.0432E-03 | -2.9351E-05 | 4.2352E-06 | -1.8071E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4182 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.45 deg | 3.32 | mm | 0.0664 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 3.42379): the printed height may be that of the image sensor,
  or a rounded field angle.
