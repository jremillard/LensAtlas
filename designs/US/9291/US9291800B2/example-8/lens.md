# Wide-angle lens, 8 elements, 3.04 mm, f/1.44

- lens: US9291800B2/example-8
- source: US9291800B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 1.44
- half_field_deg: 47.38
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup
apparatus including the same". It has 8 elements and 2 aspheric surfaces. The focal length is 3.04
mm at f/1.44, with a half field of 47.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.29 | 1.2 | 1.585 / 30 | element 1 |
| 2 | 18.09 | 1.08 | air |  |
| 3 | 9.748 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 5.255 | 1.19 | air |  |
| 5 | 5.981 | 0.8 | 1.6935 / 53.2 | element 3, asphere |
| 6 | 2.585 | 5.11 | air | asphere |
| 7 | 28.63 | 1.7 | 2.001 / 29.1 | element 4 |
| 8 | -13.722 | 2.72 | air |  |
| 9 | infinity | 2.47 | air | stop |
| 10 | 22.518 | 0.8 | 1.95906 / 17.5 | element 5 |
| 11 | 6.223 | 2.66 | 1.497 / 81.5 | element 6 |
| 12 | -9.38 | 0.1 | air |  |
| 13 | 28.102 | 1.53 | 1.497 / 81.5 | element 7 |
| 14 | -23.071 | 0.05 | air |  |
| 15 | 8.429 | 2.14 | 1.7725 / 49.6 | element 8 |
| 16 | 376.608 | 3.97 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -1.32242 | 5.20488E-04 | -1.48931E-04 | 1.11905E-05 | -4.18229E-07 | 6.39074E-09 |
| 6 | -0.999466 | 3.58264E-03 | -4.7468E-04 | 4.62609E-05 | -2.61091E-06 | 5.95543E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.51 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.38 deg | 3 | mm | 0.06 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
