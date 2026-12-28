# Camera lens, 8 elements, 12.8 mm, f/1.3

- lens: US12535661B2/example-5
- source: US12535661B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.8
- f_number: 1.3
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 8 elements and 4 aspheric surfaces. The focal length is 12.8 mm at f/1.3,
with a half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.592 | 1 | 2.001 / 29.1 | element 1 |
| 2 | 35.757 | 2.22 | air |  |
| 3 | -12.45 | 0.49 | 1.64769 / 33.8 | element 2 |
| 4 | 18.208 | 1 | air |  |
| 5 | infinity | -0.87 | air | stop |
| 6 | 12.197 | 2.94 | 1.85135 / 40.1 | element 3, asphere |
| 7 | -16.387 | 0.1 | air | asphere |
| 8 | 118.52 | 2.02 | 1.72916 / 54.7 | element 4 |
| 9 | -11.807 | 0.49 | 1.8081 / 22.8 | element 5 |
| 10 | 14.19 | 0.47 | air |  |
| 11 | 16.029 | 0.5 | 1.78472 / 25.7 | element 6 |
| 12 | 8.467 | 4.23 | 2.001 / 29.1 | element 7 |
| 13 | -71.075 | 4.53 | air |  |
| 14 | 25.229 | 1.1 | 1.5311 / 55.9 | element 8, asphere |
| 15 | 7.268 | 1.06 | air | asphere |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.14931E-04 | 4.45417E-07 | -2.36743E-08 | 0 | 0 |
| 7 | 0 | 5.95842E-05 | 2.16407E-07 | -1.41825E-08 | 0 | 0 |
| 14 | 0 | -6.87777E-03 | 2.46251E-04 | -7.49558E-06 | 9.35756E-08 | 0 |
| 15 | 0 | -6.38748E-03 | 2.48242E-04 | -7.63309E-06 | 1.27959E-07 | -9.02853E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.8 | mm | 0.0512 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.0 deg | 8 | mm | 0.16 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
