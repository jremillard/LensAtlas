# Wide-angle lens, 11 elements, 4.89 mm, f/2.8

- lens: US11892708B2/example-4
- source: US11892708B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: 2.8
- half_field_deg: 102.44
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Stereoscopic optical system and image
pickup apparatus". It has 11 elements and one aspheric surface. The focal length is 4.89 mm at
f/2.8, with a half field of 102.44 degrees.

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
- Half field: 102.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.204 | 1.75 | 2.001 / 29.1 | element 1 |
| 2 | 10.624 | 7.72 | air |  |
| 3 | 24.232 | 0.95 | 2.001 / 29.1 | element 2 |
| 4 | 12.748 | 6.79 | air |  |
| 5 | -12.957 | 0.95 | 1.854 / 40.4 | element 3 |
| 6 | 278.285 | 2.15 | air | asphere |
| 7 | -48.376 | 4.1 | 2.001 / 29.1 | element 4 |
| 8 | -14.676 | 6.9 | air |  |
| 9 | infinity | 13 | 1.51633 / 64.1 |  |
| 10 | infinity | 1.5 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 44.079 | 0.7 | 1.83481 / 42.7 | element 5 |
| 13 | 13.067 | 3.8 | 1.54072 / 47.2 | element 6 |
| 14 | -17.531 | 3.25 | air |  |
| 15 | infinity | 12 | 1.51633 / 64.1 |  |
| 16 | infinity | 1.5 | air |  |
| 17 | 33.445 | 3.77 | 1.497 / 81.5 | element 7 |
| 18 | -12.867 | 0.85 | 1.804 / 46.6 | element 8 |
| 19 | -34.227 | 0 | air |  |
| 20 | 27.869 | 4.13 | 1.497 / 81.5 | element 9 |
| 21 | -22.81 | 0.3 | air |  |
| 22 | 148.722 | 0.75 | 1.95375 / 32.3 | element 10 |
| 23 | 10.283 | 6.47 | 1.497 / 81.5 | element 11 |
| 24 | -27.769 | 13.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 3.25358E-05 | 2.20598E-07 | -6.10712E-09 | 3.74834E-11 | -7.69846E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.51 | mm | 0.054 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 8.75 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
