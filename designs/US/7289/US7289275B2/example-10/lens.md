# Telephoto lens, 7 elements, 4.69 mm, f/2.56

- lens: US7289275B2/example-10
- source: US7289275B2
- example: Numerical Example 10, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: 2.56
- half_field_deg: 0.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup
apparatus having the system". It has 7 elements and 2 aspheric surfaces. The focal length is 4.69 mm
at f/2.56, with a half field of 0.5 degrees.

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
- Half field: 0.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.388 | 1.8 | 1.882997 / 40.8 | element 1 |
| 2 | 5.087 | 2.9 | air | asphere |
| 3 | 9.529 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 16.168 | 20.79 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 13.199 | 1.5 | 1.693501 / 53.2 | element 3 |
| 7 | 554.461 | 0.1 | air |  |
| 8 | 6.184 | 2.25 | 1.696797 / 55.5 | element 4, asphere |
| 9 | -18.358 | 1.6 | 1.901355 / 31.6 | element 5 |
| 10 | 5.115 | 0.81 | air |  |
| 11 | 22.733 | 1.3 | 1.719995 / 50.2 | element 6 |
| 12 | -16.955 | 5.06 | air |  |
| 13 | 16.884 | 1.6 | 1.48749 / 70.2 | element 7 |
| 14 | -49.68 | 3.58 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.500551 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.49618 | 8.75196E-04 | -3.59972E-07 | 3.46972E-10 |
| 8 | -0.433552 | 1.86343E-04 | 5.39556E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
