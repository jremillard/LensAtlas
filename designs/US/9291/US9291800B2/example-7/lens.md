# Wide-angle lens, 8 elements, 3.01 mm, f/1.85

- lens: US9291800B2/example-7
- source: US9291800B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- f_number: 1.85
- half_field_deg: 47.86
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup
apparatus including the same". It has 8 elements and 2 aspheric surfaces. The focal length is 3.01
mm at f/1.85, with a half field of 47.86 degrees.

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
- Half field: 47.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.07 | 1.2 | 1.585 / 30 | element 1 |
| 2 | 35.87 | 18.91 | air |  |
| 3 | 10.866 | 0.8 | 1.72916 / 54.7 | element 2 |
| 4 | 4.803 | 1.11 | air |  |
| 5 | 5.693 | 0.8 | 1.55332 / 71.7 | element 3, asphere |
| 6 | 2.442 | 5.21 | air | asphere |
| 7 | 35.65 | 1.87 | 1.90366 / 31.3 | element 4 |
| 8 | -10.719 | 2.78 | air |  |
| 9 | infinity | 1.98 | air | stop |
| 10 | 29.399 | 0.8 | 1.92286 / 18.9 | element 5 |
| 11 | 5.765 | 2.82 | 1.55332 / 71.7 | element 6 |
| 12 | -9.831 | 0.15 | air |  |
| 13 | 24.395 | 1.69 | 1.51633 / 64.1 | element 7 |
| 14 | -22.065 | 0.1 | air |  |
| 15 | 9.534 | 1.91 | 1.7725 / 49.6 | element 8 |
| 16 | 132.428 | 3.99 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -0.949449 | 1.49704E-03 | -1.99514E-04 | 1.10616E-05 | -3.91278E-07 | 6.43519E-09 |
| 6 | -0.917463 | 4.58466E-03 | -4.11385E-04 | 3.09367E-05 | -2.81263E-06 | 9.70174E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.012 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.86 deg | 3 | mm | 0.06 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
