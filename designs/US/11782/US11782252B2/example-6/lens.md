# Wide-angle lens, 12 elements, 21.36 mm, f/1.85

- lens: US11782252B2/example-6
- source: US11782252B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.36
- f_number: 1.85
- half_field_deg: 45.37
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 21.36
mm at f/1.85, with a half field of 45.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.368 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.625 | 2.3 | 1.883 / 40.8 | element 1 |
| 2 | 19.973 | 9.65 | air |  |
| 3 | 97.209 | 2 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 21.326 | 7.63 | air | asphere |
| 5 | 36.738 | 5.31 | 2.00069 / 25.5 | element 3 |
| 6 | 480.286 | 9.06 | air |  |
| 7 | -30.454 | 1.15 | 1.5927 / 35.3 | element 4 |
| 8 | 69.634 | 1.8 | air |  |
| 9 | 47.02 | 4.26 | 2.001 / 29.1 | element 5 |
| 10 | -71.406 | 2.84 | air |  |
| 11 | infinity | 2.28 | air | stop |
| 12 | 37.424 | 6.7 | 1.497 / 81.5 | element 6 |
| 13 | -22.021 | 1.2 | 2.00272 / 19.3 | element 7 |
| 14 | 233.42 | 4.87 | air |  |
| 15 | 26.449 | 5.54 | 1.497 / 81.5 | element 8 |
| 16 | -61.434 | 3.13 | air |  |
| 17 | 33.156 | 3.83 | 1.95906 / 17.5 | element 9 |
| 18 | 352.565 | 4.89 | air |  |
| 19 | -62.492 | 1.1 | 1.86966 / 20 | element 10 |
| 20 | 74.819 | 2.81 | air |  |
| 21 | -64.366 | 1.6 | 1.88202 / 37.2 | element 11, asphere |
| 22 | -348.609 | 3.47 | air | asphere |
| 23 | 57.982 | 3.37 | 1.883 / 40.8 | element 12 |
| 24 | 209.001 | 12.02 | air |  |
| 25 | infinity | 1 | 1.51633 / 64.1 |  |
| 26 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.39713E-06 | -6.1893E-08 | 1.64082E-10 | -2.13584E-13 |
| 4 | 0 | -1.35737E-05 | -1.22108E-07 | 2.45038E-10 | -4.58318E-13 |
| 21 | 0 | -1.81608E-05 | -1.52507E-07 | -1.75893E-10 | 0 |
| 22 | 0 | 3.57569E-05 | -6.07934E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.36 | mm | 0.0854 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.88 | mm | 0.0555 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.368 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
