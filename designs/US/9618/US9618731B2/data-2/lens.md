# Wide-angle lens, 6 elements, 2.68 mm, f/2.88

- lens: US9618731B2/data-2
- source: US9618731B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.88
- half_field_deg: 49.78
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 6 elements and 2 aspheric surfaces. The focal length is 2.68
mm at f/2.88, with a half field of 49.78 degrees.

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
- Half field: 49.78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.642 | 0.6 | 1.7725 / 49.6 | element 1 |
| 2 | 3.333 | 1.66 | air |  |
| 3 | 10.527 | 0.45 | 1.6779 / 50.7 | element 2 |
| 4 | 2.451 | 1.34 | air |  |
| 5 | 121.448 | 0.96 | 1.883 / 40.8 | element 3 |
| 6 | -8.849 | 1 | air |  |
| 7 | infinity | 1.8 | air | stop |
| 8 | 10.187 | 2.11 | 1.59201 / 67 | element 4, asphere |
| 9 | -3.357 | 0.09 | air | asphere |
| 10 | 8.738 | 2.2 | 1.48749 / 70.2 | element 5 |
| 11 | -4.25 | 0.46 | 1.89286 / 20.4 | element 6 |
| 12 | -60.727 | 2.65 | air |  |
| 13 | infinity | 0.2 | 1.51633 / 64.1 |  |
| 14 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.54592E-03 | 1.09793E-04 | 0 |
| 9 | 0 | 2.97969E-03 | -4.04537E-05 | 2.97203E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.78 deg | 3.17 | mm | 0.0634 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 2.43716): the printed height is that without distortion.
