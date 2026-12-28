# Wide-angle lens, 12 elements, 4.74 mm, f/2.8

- lens: US11892708B2/example-3
- source: US11892708B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 2.8
- half_field_deg: 105.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Stereoscopic optical system and image
pickup apparatus". It has 12 elements and one aspheric surface. The focal length is 4.74 mm at
f/2.8, with a half field of 105.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 105.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.204 | 1.75 | 2.001 / 29.1 | element 1 |
| 2 | 10.699 | 10.58 | air |  |
| 3 | -78.044 | 0.95 | 2.001 / 29.1 | element 2 |
| 4 | 24.653 | 4.81 | air |  |
| 5 | -14.061 | 0.95 | 1.91082 / 35.3 | element 3 |
| 6 | -60.746 | 1.47 | air |  |
| 7 | -43.27 | 4.57 | 2.00069 / 25.5 | element 4 |
| 8 | -13.755 | 1.5 | 1.58313 / 59.4 | element 5 |
| 9 | -14.442 | 7.07 | air | asphere |
| 10 | infinity | 13 | 1.51633 / 64.1 |  |
| 11 | infinity | 3 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 40.25 | 0.7 | 1.8707 / 40.7 | element 6 |
| 14 | 12.989 | 3.8 | 1.54072 / 47.2 | element 7 |
| 15 | -20.73 | 0.25 | air |  |
| 16 | infinity | 12 | 1.51633 / 64.1 |  |
| 17 | infinity | 1.5 | air |  |
| 18 | 18.363 | 3.55 | 1.43875 / 94.7 | element 8 |
| 19 | -20.988 | 0.2 | air |  |
| 20 | -78.396 | 0.85 | 1.83481 / 42.7 | element 9 |
| 21 | 13.807 | 3.95 | 1.497 / 81.5 | element 10 |
| 22 | -74.957 | 0.3 | air |  |
| 23 | 15.313 | 0.75 | 2.001 / 29.1 | element 11 |
| 24 | 9.426 | 6.5 | 1.497 / 81.5 | element 12 |
| 25 | -65.349 | 13.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 3.8208E-05 | 1.00161E-07 | -1.70767E-10 | 4.27075E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.51 | mm | 0.054 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 8.75 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
