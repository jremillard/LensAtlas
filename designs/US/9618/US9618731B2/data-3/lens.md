# Wide-angle lens, 6 elements, 2.57 mm, f/2.88

- lens: US9618731B2/data-3
- source: US9618731B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.57
- f_number: 2.88
- half_field_deg: 50.92
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 6 elements and 3 aspheric surfaces. The focal length is 2.57
mm at f/2.88, with a half field of 50.92 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.295 | 0.6 | 1.83481 / 42.7 | element 1 |
| 2 | 3.377 | 1.19 | air | asphere |
| 3 | 4.947 | 0.64 | 1.95906 / 17.5 | element 2 |
| 4 | 4.947 | 0.45 | 1.54701 / 46.2 | element 3 |
| 5 | 1.941 | 2.01 | air |  |
| 6 | infinity | 1.03 | air | stop |
| 7 | 8.696 | 3.74 | 1.8208 / 42.7 | element 4, asphere |
| 8 | -3.464 | 0.12 | air | asphere |
| 9 | 82.587 | 2.14 | 1.741 / 52.6 | element 5 |
| 10 | -3.814 | 0.49 | 2.1042 / 17 | element 6 |
| 11 | -15.73 | 2.93 | air |  |
| 12 | infinity | 0.2 | 1.51633 / 64.1 |  |
| 13 | infinity | 1.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.88086E-03 | 1.29962E-04 | -1.33757E-05 | 0 |
| 7 | 0 | -2.70061E-03 | 3.58514E-04 | 0 | 0 |
| 8 | 0 | 3.42379E-03 | 2.1641E-04 | -1.74455E-05 | 3.44742E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.57 | mm | 0.0103 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.07 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.92 deg | 3.17 | mm | 0.0634 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 2.45801): the printed height is that without distortion.
