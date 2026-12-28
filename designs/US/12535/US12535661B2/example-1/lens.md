# Camera lens, 8 elements, 12.393 mm, f/1.3

- lens: US12535661B2/example-1
- source: US12535661B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.393
- f_number: 1.3
- half_field_deg: 32.84
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 8 elements and 4 aspheric surfaces. The focal length is 12.393 mm at f/1.3,
with a half field of 32.84 degrees.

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
- Half field: 32.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.23 | 0.65 | 1.56732 / 42.8 | element 1 |
| 2 | -556.432 | 0.1 | air |  |
| 3 | 12.115 | 1.63 | 2.001 / 29.1 | element 2 |
| 4 | 23.466 | 1.6 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 14.904 | 2.4 | 1.76802 / 49.2 | element 3, asphere |
| 7 | -23.793 | 0.1 | air | asphere |
| 8 | 91.141 | 3.69 | 1.83481 / 42.7 | element 4 |
| 9 | -9.345 | 0.46 | 1.95906 / 17.5 | element 5 |
| 10 | 26.563 | 0.86 | air |  |
| 11 | -51 | 0.49 | 1.51742 / 52.4 | element 6 |
| 12 | 11.704 | 3.89 | 2.001 / 29.1 | element 7 |
| 13 | -30.167 | 3.37 | air |  |
| 14 | -19.774 | 1.2 | 1.5311 / 55.9 | element 8, asphere |
| 15 | 15.005 | 0.88 | air | asphere |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.13433E-04 | -1.86886E-07 | -1.33697E-08 | 0 | 0 |
| 7 | 0 | 1.63863E-04 | -1.05546E-06 | -2.97841E-09 | 0 | 0 |
| 14 | 0 | -3.79721E-03 | 8.71603E-05 | -7.64087E-07 | -1.93734E-08 | 4.17224E-10 |
| 15 | 0 | -2.85274E-03 | 7.79552E-05 | -1.39826E-06 | 1.42733E-08 | -6.07417E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.393 | mm | 0.0496 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.84 deg | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 7.42481): the printed height is that without distortion.
