# Wide-angle lens, 7 elements, 10.197 mm, f/2.47

- lens: US11927723B2/example-1
- source: US11927723B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.197
- f_number: 2.47
- half_field_deg: 70.54
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
in-vehicle system, and moving apparatus". It has 7 elements and 5 aspheric surfaces. The focal
length is 10.197 mm at f/2.47, with a half field of 70.54 degrees.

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
- Half field: 70.536 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.124 | 2.3 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 20.26 | 6.75 | air | asphere |
| 3 | -143.7 | 0.8 | 1.58144 / 40.8 | element 2 |
| 4 | 7.535 | 11.88 | air |  |
| 5 | 3213.533 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | -15.743 | 4.09 | air |  |
| 7 | infinity | 4.11 | air | stop |
| 8 | 11.989 | 1.63 | 1.53775 / 74.7 | element 4 |
| 9 | -20.825 | 5.43 | air |  |
| 10 | -6.237 | 0.42 | 1.92286 / 18.9 | element 5 |
| 11 | -512.318 | 0.12 | air |  |
| 12 | 24.845 | 3.84 | 1.76802 / 49.2 | element 6 |
| 13 | -51.714 | 0.1 | air | asphere |
| 14 | 9.398 | 3.17 | 1.85135 / 40.1 | element 7, asphere |
| 15 | 4174.072 | 2.37 | air | asphere |
| 16 | infinity | 1 | 1.51633 / 64.1 |  |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.23948E-04 | -1.33403E-06 | 0 |
| 2 | 0 | 2.82836E-04 | -2.77424E-06 | 1.95302E-08 |
| 13 | 0 | -1.03701E-03 | 8.02917E-06 | 0 |
| 14 | 0 | -5.64284E-04 | -3.65221E-06 | 0 |
| 15 | 0 | -5.71632E-04 | 5.2769E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.197 | mm | 0.0408 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.536 deg | 5.199 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
