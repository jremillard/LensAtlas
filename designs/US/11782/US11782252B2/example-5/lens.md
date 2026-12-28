# Wide-angle lens, 13 elements, 21.36 mm, f/1.85

- lens: US11782252B2/example-5
- source: US11782252B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 13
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
apparatus including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 21.36
mm at f/1.85, with a half field of 45.37 degrees.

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
- Half field: 45.365 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.455 | 3.12 | 2.00069 / 25.5 | element 1 |
| 2 | 83.364 | 0.2 | air |  |
| 3 | 52.627 | 2.3 | 1.883 / 40.8 | element 2 |
| 4 | 18.52 | 9.82 | air |  |
| 5 | 380.179 | 2 | 1.58313 / 59.4 | element 3, asphere |
| 6 | 19.986 | 4.17 | air | asphere |
| 7 | 31.813 | 5.06 | 2.00069 / 25.5 | element 4 |
| 8 | 352.505 | 7.81 | air |  |
| 9 | -26.377 | 1.15 | 1.5927 / 35.3 | element 5 |
| 10 | 114.847 | 1.8 | air |  |
| 11 | 52.014 | 4.14 | 1.95375 / 32.3 | element 6 |
| 12 | -54.889 | 5.59 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 40.351 | 6.53 | 1.497 / 81.5 | element 7 |
| 15 | -20.264 | 1.2 | 2.00272 / 19.3 | element 8 |
| 16 | -293.49 | 6.78 | air |  |
| 17 | 26.201 | 5.79 | 1.55032 / 75.5 | element 9 |
| 18 | -68.817 | 2.81 | air |  |
| 19 | 33.568 | 3.23 | 1.98612 / 16.5 | element 10 |
| 20 | 97.502 | 2.9 | air |  |
| 21 | -1614.174 | 1.3 | 1.64769 / 33.8 | element 11 |
| 22 | 38.517 | 4.86 | air |  |
| 23 | -92.931 | 1.7 | 1.88202 / 37.2 | element 12, asphere |
| 24 | 124.28 | 0.15 | air | asphere |
| 25 | 33.861 | 5.36 | 1.497 / 81.5 | element 13 |
| 26 | 178.767 | 13.02 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.97503E-06 | -8.53634E-09 | 2.86069E-11 | -4.04056E-14 |
| 6 | 0 | -2.33351E-05 | -6.00018E-08 | 7.47792E-11 | -3.86825E-13 |
| 23 | 0 | -8.94876E-05 | 3.16064E-07 | -1.13913E-09 | 0 |
| 24 | 0 | -3.4819E-05 | 4.0897E-07 | -8.9866E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.36 | mm | 0.0854 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.88 | mm | 0.0595 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.365 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
