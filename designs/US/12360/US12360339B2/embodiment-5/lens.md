# Camera lens, 8 elements, 20.1 mm, f/2.9

- lens: US12360339B2/embodiment-5
- source: US12360339B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.1
- f_number: 2.9
- half_field_deg: 42.16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
having the same". It has 8 elements and 2 aspheric surfaces. The focal length is 20.1 mm at f/2.9,
with a half field of 42.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 370.091 | 1.2 | 1.6516 / 58.5 | element 1 |
| 2 | 10.962 | 11.82 | air |  |
| 3 | 23.532 | 2.35 | 1.816 / 46.6 | element 2 |
| 4 | -261.263 | 1.97 | air |  |
| 5 | infinity | 1.8 | air | stop |
| 6 | 55 | 6.46 | 1.816 / 46.6 | element 3 |
| 7 | -9.617 | 0.91 | 1.90366 / 31.3 | element 4 |
| 8 | -22.024 | 4.64 | air |  |
| 9 | -15.178 | 0.92 | 1.69895 / 30.1 | element 5 |
| 10 | 37.405 | 3.54 | 1.59282 / 68.6 | element 6 |
| 11 | -45.47 | 2.59 | air |  |
| 12 | -18.407 | 2.1 | 1.5311 / 55.9 | element 7, asphere |
| 13 | -15.903 | 6.8 | air | asphere |
| 14 | 111.462 | 5.73 | 1.51633 / 64.1 | element 8 |
| 15 | -53.364 | 11.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 0 | -4.23116E-05 | -3.29069E-07 | 3.49757E-08 | -2.97301E-10 | 7.14062E-13 | -9.3972E-16 |
| 13 | 0 | 5.00081E-05 | -5.09273E-07 | 3.35843E-08 | -2.22271E-10 | 2.0327E-13 | 1.10164E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.1 | mm | 0.0804 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11.16 | mm | 0.0446 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.16 deg | 18.2 | mm | 0.364 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants, aspheric terms.
- **Doubtful value** `ih` (calculated 15.9942): the printed height is that without distortion.
