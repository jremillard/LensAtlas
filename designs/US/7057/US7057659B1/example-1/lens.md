# Camera lens, 5 elements, 5.56 mm, f/2.88

- lens: US7057659B1/example-1
- source: US7057659B1
- example: Numerical Example 1, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.56
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Image pickup device and image pickup optical
system". It has 5 elements and one aspheric surface. The focal length is 5.56 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.002 | 2.42 | 1.84666 / 23.78 | element 1 |
| 2 | 56.971 | 0.25 | air |  |
| 3 | 8.44 | 0.87 | 1.48749 / 70.21 | element 2 |
| 4 | 2.551 | 2.43 | air |  |
| 5 | infinity | 1 | air |  |
| 6 | infinity | 1.2 | air |  |
| 7 | -8.754 | 0.8 | 1.84666 / 23.78 | element 3 |
| 8 | 10.5 | 3.77 | 1.72916 / 54.68 | element 4 |
| 9 | -5.469 | 0.15 | air |  |
| 10 | 10.25 | 3.33 | 1.56384 / 60.67 | element 5, asphere |
| 11 | -12.678 | 2 | air |  |
| 12 | infinity | 1.91 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.87 | air |  |
| 15 | infinity | 0.75 | 1.48749 / 70.23 |  |
| 16 | infinity | 1.4633 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0 | -3.6137E-04 | 6.0453E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
