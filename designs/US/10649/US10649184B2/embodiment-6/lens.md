# Wide-angle lens, 8 elements, 2 mm, f/2

- lens: US10649184B2/embodiment-6
- source: US10649184B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2
- half_field_deg: 90.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 8 elements and 4 aspheric surfaces. The focal length is 2 mm
at f/2, with a half field of 90.2 degrees.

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
- Half field: 90.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.507 | 1.25 | 1.48749 / 70.2 | element 1 |
| 2 | 10.511 | 3.06 | air |  |
| 3 | 15.428 | 1 | 1.95906 / 17.5 | element 2 |
| 4 | 7.299 | 5.53 | air |  |
| 5 | -30.857 | 1 | 1.72903 / 54 | element 3, asphere |
| 6 | 3.923 | 1.59 | air | asphere |
| 7 | 9.089 | 13.77 | 2.00069 / 25.5 | element 4 |
| 8 | -30.3 | 1.45 | air |  |
| 9 | infinity | 1.1 | air | stop |
| 10 | 6.33 | 5.69 | 1.497 / 81.5 | element 5 |
| 11 | -6.332 | 0.41 | air |  |
| 12 | -4.591 | 0.4 | 1.85478 / 24.8 | element 6 |
| 13 | 37.865 | 2.66 | 1.497 / 81.5 | element 7 |
| 14 | -6.205 | 0.3 | air |  |
| 15 | 10.007 | 3.12 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -7.135 | 1.46 | air | asphere |
| 17 | infinity | 1.6 | 1.5163 / 64.1 |  |
| 18 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 3.99706 | 0 | 7.54242E-07 | -4.06321E-07 | 9.99311E-09 |
| 6 | -3.19199 | 2.82797E-03 | -9.139E-05 | -4.23232E-07 | 7.13283E-08 |
| 15 | 1.04119 | -1.28724E-03 | 5.41024E-05 | -3.15358E-06 | 4.81716E-08 |
| 16 | 0.0522651 | 1.16275E-03 | -1.42289E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.51 | mm | 0.018 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 4 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
