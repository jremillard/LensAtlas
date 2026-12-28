# Wide-angle lens, 12 elements, 4.78 mm, f/2.8

- lens: US11892708B2/example-1
- source: US11892708B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 2.8
- half_field_deg: 104.88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Stereoscopic optical system and image
pickup apparatus". It has 12 elements and one aspheric surface. The focal length is 4.78 mm at
f/2.8, with a half field of 104.88 degrees.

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
- Half field: 104.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.245 | 1.75 | 2.001 / 29.1 | element 1 |
| 2 | 10.727 | 8.36 | air |  |
| 3 | 40.942 | 0.95 | 1.95375 / 32.3 | element 2 |
| 4 | 17.998 | 5.62 | air |  |
| 5 | -14.473 | 0.95 | 1.883 / 40.8 | element 3 |
| 6 | 485.4 | 2.55 | air |  |
| 7 | -30.711 | 4.23 | 2.00069 / 25.5 | element 4 |
| 8 | -13.665 | 0.59 | air |  |
| 9 | -12.726 | 1.55 | 1.58313 / 59.4 | element 5 |
| 10 | -13.253 | 6.9 | air | asphere |
| 11 | infinity | 13 | 1.51633 / 64.1 |  |
| 12 | infinity | 3 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 34.485 | 0.7 | 1.90043 / 37.4 | element 6 |
| 15 | 12.617 | 3.8 | 1.54072 / 47.2 | element 7 |
| 16 | -19.342 | 0.25 | air |  |
| 17 | infinity | 12 | 1.51633 / 64.1 |  |
| 18 | infinity | 1.63 | air |  |
| 19 | 13.588 | 3.89 | 1.43875 / 94.7 | element 8 |
| 20 | -19.839 | 0.2 | air |  |
| 21 | -41.411 | 0.85 | 1.83481 / 42.7 | element 9 |
| 22 | 9.542 | 5.12 | 1.497 / 81.5 | element 10 |
| 23 | -25.605 | 0.3 | air |  |
| 24 | 23.211 | 0.75 | 1.90043 / 37.4 | element 11 |
| 25 | 13.141 | 4.61 | 1.497 / 81.5 | element 12 |
| 26 | -73.713 | 13.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.30939E-05 | -1.46934E-08 | 8.65575E-10 | -1.57365E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.51 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 8.75 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
