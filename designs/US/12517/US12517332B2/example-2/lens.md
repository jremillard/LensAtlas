# Wide-angle lens, 18 elements, -4.32 mm, f/2.91

- lens: US12517332B2/example-2
- source: US12517332B2
- example: Numerical Example 2, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -4.32
- f_number: 2.91
- half_field_deg: 113.09
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup
apparatus having the same". It has 18 elements and one aspheric surface. The focal length is -4.32
mm at f/2.91, with a half field of 113.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 113.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.141 | 1.2 | 2.00069 / 25.5 | element 1 |
| 2 | 10.869 | 6.18 | air |  |
| 3 | 13.527 | 1 | 1.8081 / 22.8 | element 2 |
| 4 | 6.393 | 4.23 | air |  |
| 5 | 23.297 | 0.7 | 1.58313 / 59.4 | element 3, asphere |
| 6 | 4.827 | 2.48 | air |  |
| 7 | infinity | 10 | 1.883 / 40.8 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 25.867 | 1 | 1.85478 / 24.8 | element 4 |
| 11 | 17.257 | 3.16 | 1.59522 / 67.7 | element 5 |
| 12 | -10.197 | 1.56 | air |  |
| 13 | 21.254 | 4.94 | 1.59522 / 67.7 | element 6 |
| 14 | -54.738 | 0.2 | air |  |
| 15 | 12.169 | 5.73 | 1.59522 / 67.7 | element 7 |
| 16 | -29.178 | 1.19 | air |  |
| 17 | -12.705 | 1.2 | 1.85478 / 24.8 | element 8 |
| 18 | 10.564 | 3.54 | air |  |
| 19 | 21.21 | 4.69 | 2.001 / 29.1 | element 9 |
| 20 | -16.249 | 0.77 | air |  |
| 21 | -13.498 | 0.8 | 1.738 / 32.3 | element 10 |
| 22 | -42.853 | 0.2 | air |  |
| 23 | 57.926 | 6.02 | 1.72916 / 54.7 | element 11 |
| 24 | -44.752 | 26.32 | air |  |
| 25 | 323.471 | 3.72 | 2.00069 / 25.5 | element 12 |
| 26 | -40.326 | 6.86 | air |  |
| 27 | 22.451 | 4.1 | 1.43875 / 94.7 | element 13 |
| 28 | -24.522 | 1 | 1.66565 / 35.6 | element 14 |
| 29 | -106.18 | 14.11 | air |  |
| 30 | -58.41 | 1 | 1.90366 / 31.3 | element 15 |
| 31 | 14.624 | 4.3 | 1.43875 / 94.7 | element 16 |
| 32 | -15.607 | 0.2 | air |  |
| 33 | 22.815 | 7.33 | 1.48749 / 70.2 | element 17 |
| 34 | -129.473 | 0.61 | air |  |
| 35 | 31.689 | 3.32 | 1.48749 / 70.2 | element 18 |
| 36 | 51.175 | 24.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -9.73252E-04 | -2.35587E-06 | 2.89929E-07 | -1.39245E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -4.32 | mm | 0.0173 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 24.98 | mm | 0.0999 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 8.55 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
