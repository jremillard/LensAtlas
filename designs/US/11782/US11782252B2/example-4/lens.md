# Wide-angle lens, 15 elements, 20.485 mm, f/1.44

- lens: US11782252B2/example-4
- source: US11782252B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.485
- f_number: 1.44
- half_field_deg: 46.56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus including the same". It has 15 elements and 5 aspheric surfaces. The focal length is
20.485 mm at f/1.44, with a half field of 46.56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.565 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.082 | 3.67 | 1.963 / 24.1 | element 1 |
| 2 | 114.339 | 0.25 | air |  |
| 3 | 78.465 | 2.2 | 1.91082 / 35.3 | element 2 |
| 4 | 20.152 | 11.46 | air |  |
| 5 | -667.984 | 2 | 1.4971 / 81.6 | element 3, asphere |
| 6 | 22.069 | 4.48 | air | asphere |
| 7 | 41.136 | 5.68 | 1.963 / 24.1 | element 4 |
| 8 | -369.876 | 9.33 | air |  |
| 9 | -27.196 | 1.15 | 1.90366 / 31.3 | element 5 |
| 10 | -96.314 | 1.6 | air |  |
| 11 | 89.37 | 5.12 | 2.00069 / 25.5 | element 6 |
| 12 | -60.812 | 6.29 | air |  |
| 13 | infinity | 0.81 | air | stop |
| 14 | 66.463 | 8.86 | 1.497 / 81.5 | element 7 |
| 15 | -25.422 | 1.1 | 1.86966 / 20 | element 8 |
| 16 | 86.939 | 0.3 | air |  |
| 17 | 32.356 | 1.3 | 2.00272 / 19.3 | element 9 |
| 18 | 20.596 | 9.45 | 1.76802 / 49.2 | element 10 |
| 19 | -195.625 | 5.46 | air | asphere |
| 20 | 41.001 | 6.36 | 1.98612 / 16.5 | element 11 |
| 21 | -249.338 | 2.92 | air |  |
| 22 | 57.264 | 5.49 | 1.497 / 81.5 | element 12 |
| 23 | -84.644 | 0.2 | air |  |
| 24 | -115.46 | 1.3 | 1.74 / 28.3 | element 13 |
| 25 | 38.29 | 7.14 | air |  |
| 26 | -57.42 | 1.5 | 1.9515 / 29.8 | element 14, asphere |
| 27 | 160.409 | 0.3 | air | asphere |
| 28 | 71.732 | 5.79 | 1.816 / 46.6 | element 15 |
| 29 | -80.375 | 11.3 | air |  |
| 30 | infinity | 1 | 1.51633 / 64.1 |  |
| 31 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -7.32632E-07 | -9.91938E-09 | 4.49119E-11 | -7.81269E-14 |
| 6 | 0 | -2.47848E-05 | -3.94834E-08 | 7.90588E-11 | -2.92105E-13 |
| 19 | 0 | 7.76814E-06 | -1.07177E-09 | -2.42865E-12 | -4.3454E-15 |
| 26 | 0 | -3.12808E-05 | -3.54254E-08 | -2.51064E-10 | 0 |
| 27 | 0 | 2.47568E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.485 | mm | 0.0819 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.16 | mm | 0.0526 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.565 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
