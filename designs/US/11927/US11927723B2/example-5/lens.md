# Wide-angle lens, 8 elements, 10.259 mm, f/2.06

- lens: US11927723B2/example-5
- source: US11927723B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.259
- f_number: 2.06
- half_field_deg: 68.57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
in-vehicle system, and moving apparatus". It has 8 elements and 4 aspheric surfaces. The focal
length is 10.259 mm at f/2.06, with a half field of 68.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.572 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.908 | 3.2 | 1.5316 / 55.8 | element 1, asphere |
| 2 | 29.617 | 2.56 | air |  |
| 3 | -96.09 | 7 | 1.91082 / 35.3 | element 2 |
| 4 | 9.308 | 5.32 | air |  |
| 5 | -10.762 | 2.5 | 1.95906 / 17.5 | element 3 |
| 6 | -9.795 | 9.08 | air |  |
| 7 | infinity | 5.2 | air | stop |
| 8 | 9.205 | 3.22 | 1.497 / 81.5 | element 4 |
| 9 | -21.833 | 1.95 | air |  |
| 10 | 591.493 | 3.02 | 1.497 / 81.5 | element 5 |
| 11 | -6.666 | 1 | 2.001 / 29.1 | element 6 |
| 12 | -19.583 | 4.69 | air |  |
| 13 | 58.15 | 3.85 | 1.5316 / 55.8 | element 7, asphere |
| 14 | -7.163 | 1.14 | air |  |
| 15 | -9.145 | 2.04 | 1.5316 / 55.8 | element 8, asphere |
| 16 | 113.38 | 2.37 | air | asphere |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.99983E-05 | 1.03483E-07 | -1.26594E-08 | 3.49551E-11 |
| 13 | 0 | -1.33407E-03 | -2.82553E-05 | 0 | 0 |
| 15 | 0 | 1.61637E-03 | -1.05133E-05 | 0 | 0 |
| 16 | 0 | -1.49039E-03 | 1.5462E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.259 | mm | 0.041 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 68.572 deg | 5.199 | mm | 0.104 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
