# Wide-angle lens, 11 elements, 20.5 mm, f/1.85

- lens: US11714260B2/example-4
- source: US11714260B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.5
- f_number: 1.85
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, and
image pickup apparatus". It has 11 elements and 2 aspheric surfaces. The focal length is 20.5 mm at
f/1.85, with a half field of 46.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.195 | 1.57 | 1.48749 / 70.2 | element 1 |
| 2 | 18.918 | 7.01 | air |  |
| 3 | 105.995 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 25.853 | 14.19 | air |  |
| 5 | 29.535 | 4.41 | 1.90043 / 37.4 | element 3 |
| 6 | -40.982 | 1 | 1.8 / 29.8 | element 4 |
| 7 | -398.457 | 6.44 | air |  |
| 8 | infinity | 2.93 | air | stop |
| 9 | 96.281 | 1.33 | 1.7725 / 49.6 | element 5 |
| 10 | -501.436 | 2.99 | air |  |
| 11 | -19.791 | 1 | 1.85478 / 24.8 | element 6 |
| 12 | 31.208 | 4.04 | 1.497 / 81.5 | element 7 |
| 13 | -38.215 | 0.15 | air |  |
| 14 | 99.997 | 3.68 | 1.58313 / 59.4 | element 8, asphere |
| 15 | -55.869 | 0.45 | air | asphere |
| 16 | 418.363 | 5.3 | 1.8515 / 40.8 | element 9 |
| 17 | -28.156 | 1.5 | air |  |
| 18 | -110.776 | 1.87 | 1.83481 / 42.7 | element 10 |
| 19 | -57.108 | 10.5 | air |  |
| 20 | -23.854 | 1.57 | 1.51742 / 52.4 | element 11 |
| 21 | -72.046 | 11.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -1.52854E-05 | -2.71853E-08 | -4.82286E-10 | 0 | 0 |
| 15 | 0 | 1.02317E-05 | -5.45429E-08 | -1.79351E-10 | -8.19774E-13 | -9.61042E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.5 | mm | 0.082 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11.52 | mm | 0.0461 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.5 deg | 18.6 | mm | 0.372 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
