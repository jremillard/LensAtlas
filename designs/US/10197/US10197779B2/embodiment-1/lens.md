# Wide-angle lens, 9 elements, 2 mm, f/2

- lens: US10197779B2/embodiment-1
- source: US10197779B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 9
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

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 2 mm
at f/2, with a half field of 90.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.64 | 1.25 | 1.7725 / 49.6 | element 1 |
| 2 | 10.334 | 3.08 | air |  |
| 3 | 13.519 | 1 | 1.95906 / 17.5 | element 2 |
| 4 | 7.083 | 4.69 | air |  |
| 5 | 8.181 | 1 | 1.76802 / 49.2 | element 3, asphere |
| 6 | 3.33 | 3 | air | asphere |
| 7 | -13.041 | 0.6 | 1.59522 / 67.7 | element 4 |
| 8 | 8.521 | 6.87 | 2.00069 / 25.5 | element 5 |
| 9 | -15.485 | 1.65 | air |  |
| 10 | infinity | 1.1 | air | stop |
| 11 | 5.634 | 4.46 | 1.497 / 81.5 | element 6 |
| 12 | -5.636 | 0.51 | air |  |
| 13 | -4.287 | 0.4 | 1.85478 / 24.8 | element 7 |
| 14 | 10.208 | 2.72 | 1.497 / 81.5 | element 8 |
| 15 | -6.064 | 0.33 | air |  |
| 16 | 9.089 | 3.52 | 1.55332 / 71.7 | element 9, asphere |
| 17 | -7.138 | 1.46 | air | asphere |
| 18 | infinity | 1.6 | 1.5163 / 64.1 |  |
| 19 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1.74182 | 0 | -5.36705E-05 | 1.23192E-06 | -3.06369E-09 |
| 6 | -1.16929 | 1.39638E-03 | -1.20156E-04 | -1.51135E-06 | 2.35477E-07 |
| 16 | -1.89973 | -6.4575E-04 | 2.02657E-05 | -1.1409E-06 | 1.46887E-08 |
| 17 | -0.798305 | 7.08293E-04 | -1.49882E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.51 | mm | 0.018 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 4 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
