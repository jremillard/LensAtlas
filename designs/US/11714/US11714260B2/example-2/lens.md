# Wide-angle lens, 11 elements, 20.6 mm, f/1.85

- lens: US11714260B2/example-2
- source: US11714260B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.6
- f_number: 1.85
- half_field_deg: 46.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, and
image pickup apparatus". It has 11 elements and one aspheric surface. The focal length is 20.6 mm at
f/1.85, with a half field of 46.4 degrees.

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
- Half field: 46.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.658 | 1.57 | 1.48749 / 70.2 | element 1 |
| 2 | 17.433 | 7.73 | air |  |
| 3 | 82.62 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 22.068 | 13.94 | air |  |
| 5 | 28.055 | 5.75 | 1.90043 / 37.4 | element 3 |
| 6 | -26.19 | 1 | 1.8 / 29.8 | element 4 |
| 7 | -678.364 | 6.06 | air |  |
| 8 | infinity | 2.86 | air | stop |
| 9 | 74.46 | 1.4 | 1.7725 / 49.6 | element 5 |
| 10 | -3498.619 | 2.98 | air |  |
| 11 | -20.479 | 1 | 1.85478 / 24.8 | element 6 |
| 12 | 30.759 | 3.15 | 1.497 / 81.5 | element 7 |
| 13 | -76.152 | 0.29 | air |  |
| 14 | 107.343 | 4.13 | 1.58313 / 59.4 | element 8 |
| 15 | -42.035 | 0.15 | air | asphere |
| 16 | 108.394 | 4.96 | 1.8515 / 40.8 | element 9 |
| 17 | -35.438 | 1.5 | air |  |
| 18 | -72.427 | 1.84 | 1.83481 / 42.7 | element 10 |
| 19 | -45.108 | 10.5 | air |  |
| 20 | -23.819 | 1.57 | 1.51742 / 52.4 | element 11 |
| 21 | -53.298 | 11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | 2.14904E-05 | -6.26885E-09 | 3.11936E-10 | -1.9659E-12 | 3.25155E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.6 | mm | 0.0824 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.4 deg | 18.71 | mm | 0.374 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
