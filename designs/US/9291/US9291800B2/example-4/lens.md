# Wide-angle lens, 6 elements, 2 mm, f/1.85

- lens: US9291800B2/example-4
- source: US9291800B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 1.85
- half_field_deg: 59.91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup
apparatus including the same". It has 6 elements and 4 aspheric surfaces. The focal length is 2 mm
at f/1.85, with a half field of 59.91 degrees.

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
- Half field: 59.91 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.048 | 0.8 | 1.72916 / 54.7 | element 1 |
| 2 | 5.418 | 2.52 | air |  |
| 3 | 6.75 | 0.8 | 1.55332 / 71.7 | element 2, asphere |
| 4 | 2.058 | 2.98 | air | asphere |
| 5 | 19.995 | 4.45 | 2.00069 / 25.5 | element 3 |
| 6 | -18.928 | 2.24 | air |  |
| 7 | infinity | 1.51 | air | stop |
| 8 | 12.487 | 2.34 | 1.55332 / 71.7 | element 4 |
| 9 | -3.752 | 0.8 | 1.92286 / 18.9 | element 5 |
| 10 | -8.215 | 0.1 | air |  |
| 11 | 29.915 | 2.89 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -3.987 | 3.9 | air | asphere |
| 13 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.94531 | -3.09257E-04 | -1.06411E-04 | 7.59464E-06 | -2.37906E-07 | 3.10972E-09 |
| 4 | -0.958691 | 2.22709E-04 | -3.93665E-04 | 1.76771E-05 | -3.48121E-07 | 1.37046E-08 |
| 11 | -110.719 | -2.05379E-03 | -8.73467E-05 | 1.10319E-06 | -1.01202E-06 | 6.39237E-09 |
| 12 | -3.2512 | -3.44869E-03 | 4.4233E-05 | 3.41073E-06 | -9.32801E-07 | 1.92139E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.73 | mm | 0.0189 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.91 deg | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
