# Wide-angle lens, 6 elements, 2.48 mm, f/2.88

- lens: US9618731B2/data-4
- source: US9618731B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.48
- f_number: 2.88
- half_field_deg: 51.99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 6 elements and 4 aspheric surfaces. The focal length is 2.48
mm at f/2.88, with a half field of 51.99 degrees.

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
- Half field: 51.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.48 | 0.6 | 1.6968 / 55.5 | element 1 |
| 2 | 3.579 | 1.34 | air |  |
| 3 | 7.703 | 0.5 | 1.6935 / 53.2 | element 2, asphere |
| 4 | 2.284 | 1.4 | air | asphere |
| 5 | 12.052 | 1.72 | 1.70154 / 41.2 | element 3 |
| 6 | -12.052 | 0.06 | air |  |
| 7 | infinity | 2.31 | air | stop |
| 8 | 9.461 | 2.27 | 1.59201 / 67 | element 4, asphere |
| 9 | -3.394 | 0.1 | air | asphere |
| 10 | 8.922 | 2.2 | 1.48749 / 70.2 | element 5 |
| 11 | -6.104 | 0.45 | 1.95906 / 17.5 | element 6 |
| 12 | 126.862 | 3.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.89811E-03 | -3.19022E-04 | 0 | 0 |
| 4 | 0 | -4.6959E-04 | 9.20615E-04 | -2.31641E-04 | -6.94765E-05 |
| 8 | 0 | -2.84486E-03 | 1.65312E-04 | 0 | 0 |
| 9 | 0 | 3.59159E-03 | -9.10774E-06 | 3.06456E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.48 | mm | 0.00992 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 3.78 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.99 deg | 3.17 | mm | 0.0634 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 2.30561): the printed height is that without distortion.
