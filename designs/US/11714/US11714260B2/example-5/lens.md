# Camera lens, 11 elements, 24.6 mm, f/1.85

- lens: US11714260B2/example-5
- source: US11714260B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.6
- f_number: 1.85
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, and image
pickup apparatus". It has 11 elements and one aspheric surface. The focal length is 24.6 mm at
f/1.85, with a half field of 41.3 degrees.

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
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 264.891 | 1.57 | 1.51742 / 52.4 | element 1 |
| 2 | 15.736 | 14.57 | air |  |
| 3 | 29.703 | 3.45 | 1.90366 / 31.3 | element 2 |
| 4 | -1467.268 | 0.16 | air |  |
| 5 | 51.003 | 5.35 | 1.804 / 46.5 | element 3 |
| 6 | -22.603 | 1.05 | 1.64769 / 33.8 | element 4 |
| 7 | 43.603 | 4.03 | air |  |
| 8 | infinity | 2.26 | air | stop |
| 9 | -281.459 | 1.68 | 1.72916 / 54.7 | element 5 |
| 10 | -41.378 | 1.14 | air |  |
| 11 | -17.748 | 1 | 1.85478 / 24.8 | element 6 |
| 12 | 27.023 | 3.3 | 1.497 / 81.5 | element 7 |
| 13 | -78.691 | 0.15 | air |  |
| 14 | 63.292 | 4.74 | 1.91082 / 35.3 | element 8 |
| 15 | -25.839 | 0.15 | air |  |
| 16 | -44.636 | 2.1 | 1.5311 / 55.9 | element 9 |
| 17 | -44.385 | 2 | air | asphere |
| 18 | -91.245 | 1.94 | 1.6779 / 55.3 | element 10 |
| 19 | -46.955 | 10.3 | air |  |
| 20 | -23.866 | 1.57 | 1.51742 / 52.4 | element 11 |
| 21 | -45.889 | 10.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | 2.83931E-05 | -5.17075E-08 | 1.49551E-09 | -1.23012E-11 | 3.69169E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.6 | mm | 0.0984 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 10.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.3 deg | 19.32 | mm | 0.386 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
