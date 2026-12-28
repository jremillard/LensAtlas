# Wide-angle lens, 6 elements, 2.43 mm, f/2.88

- lens: US9618731B2/data-1
- source: US9618731B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 2.88
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 6 elements and 3 aspheric surfaces. The focal length is 2.43
mm at f/2.88, with a half field of 52.5 degrees.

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
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.88 | 0.6 | 1.7725 / 49.6 | element 1 |
| 2 | 3.498 | 1.49 | air |  |
| 3 | 11.931 | 0.45 | 1.6935 / 53.2 | element 2 |
| 4 | 2.392 | 1.3 | air | asphere |
| 5 | 20.368 | 1.06 | 1.883 / 40.8 | element 3 |
| 6 | -9.883 | 1 | air |  |
| 7 | infinity | 1.65 | air | stop |
| 8 | 11.069 | 1.92 | 1.59201 / 67 | element 4, asphere |
| 9 | -3.26 | 0.1 | air | asphere |
| 10 | 8.907 | 2.1 | 1.48749 / 70.2 | element 5 |
| 11 | -4.778 | 0.41 | 1.95906 / 17.5 | element 6 |
| 12 | -28.415 | 2.45 | air |  |
| 13 | infinity | 0.2 | 1.51633 / 64.1 |  |
| 14 | infinity | 1.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -6.00733E-04 | 4.04176E-04 | -1.37712E-04 |
| 8 | 0 | -3.41536E-03 | 9.91319E-05 | 0 |
| 9 | 0 | 2.90439E-03 | -3.07623E-05 | 2.69479E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.5 deg | 3.17 | mm | 0.0634 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 2.27373): the printed height is that without distortion.
