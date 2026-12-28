# Wide-angle lens, 12 elements, 21.36 mm, f/1.85

- lens: US11782252B2/example-7
- source: US11782252B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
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
| 1 | 54.177 | 2.3 | 1.816 / 46.6 | element 1 |
| 2 | 20.044 | 9.3 | air |  |
| 3 | 87.014 | 2 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 21.341 | 7.51 | air | asphere |
| 5 | 34.914 | 5.76 | 2.0033 / 28.3 | element 3 |
| 6 | 471.293 | 9.2 | air |  |
| 7 | -35.278 | 1.15 | 1.5927 / 35.3 | element 4 |
| 8 | 51.765 | 1.8 | air |  |
| 9 | 43.869 | 4.14 | 2.001 / 29.1 | element 5 |
| 10 | -88.899 | 3.11 | air |  |
| 11 | infinity | 3.2 | air | stop |
| 12 | 36.625 | 7.77 | 1.497 / 81.5 | element 6 |
| 13 | -20.631 | 1.2 | 2.00272 / 19.3 | element 7 |
| 14 | 178.185 | 2.95 | air |  |
| 15 | 28.865 | 5.1 | 1.55032 / 75.5 | element 8 |
| 16 | -55.41 | 3.5 | air |  |
| 17 | 36 | 3.79 | 1.95906 / 17.5 | element 9 |
| 18 | 1773.017 | 5.03 | air |  |
| 19 | -59.537 | 1.1 | 1.72825 / 28.5 | element 10 |
| 20 | 63.303 | 2.93 | air |  |
| 21 | -91.851 | 1.6 | 1.88202 / 37.2 | element 11, asphere |
| 22 | -31321.373 | 2.97 | air | asphere |
| 23 | 57.189 | 3.44 | 1.883 / 40.8 | element 12 |
| 24 | 218.987 | 11.96 | air |  |
| 25 | infinity | 1 | 1.51633 / 64.1 |  |
| 26 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.14973E-06 | -5.89074E-08 | 1.49456E-10 | -1.92361E-13 |
| 4 | 0 | -1.05846E-05 | -1.12184E-07 | 2.13747E-10 | -4.23379E-13 |
| 21 | 0 | -3.12505E-05 | -1.05043E-07 | -3.7054E-10 | 0 |
| 22 | 0 | 2.03266E-05 | -2.97689E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.36 | mm | 0.0854 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.82 | mm | 0.0553 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.368 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
