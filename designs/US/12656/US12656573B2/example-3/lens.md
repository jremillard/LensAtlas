# Camera lens, 8 elements, 12.2 mm, f/1.37

- lens: US12656573B2/example-3
- source: US12656573B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.2
- f_number: 1.37
- half_field_deg: 33.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "System and image capturing apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 12.2 mm at
f/1.37, with a half field of 33.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 6 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.102 | 1.1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 60.435 | 2.82 | air | asphere |
| 3 | -43.713 | 0.44 | 1.69895 / 30.1 | element 2 |
| 4 | 9.812 | 4.2 | 1.834 / 37.2 | element 3 |
| 5 | -26.101 | 1.24 | air |  |
| 6 | infinity | -0.46 | air | stop |
| 7 | 34.752 | 3.25 | 1.85135 / 40.1 | element 4, asphere |
| 8 | -15.201 | 0.1 | air | asphere |
| 9 | 11.387 | 2.8 | 1.834 / 37.2 | element 5 |
| 10 | 69.014 | 0.46 | 1.95906 / 17.5 | element 6 |
| 11 | 7.552 | 3.6 | air |  |
| 12 | -23.007 | 2.15 | 1.69895 / 30.1 | element 7 |
| 13 | -12.236 | 2.19 | air |  |
| 14 | 20.283 | 1.1 | 1.5311 / 55.9 | element 8, asphere |
| 15 | 8.129 | 1.08 | air | asphere |
| 16 | infinity | 1 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 7.6292E-04 | -1.51293E-05 | 1.1581E-07 | -8.03081E-10 | 0 |
| 2 | 0 | 1.08116E-03 | -9.48912E-06 | 6.59401E-08 | 0 | 0 |
| 7 | 0 | -4.96708E-05 | -5.81139E-07 | 8.30871E-09 | -1.26619E-10 | 0 |
| 8 | 0 | 5.56396E-06 | -2.06162E-08 | 4.56601E-10 | 0 | 0 |
| 14 | 0 | -3.77565E-03 | 7.45432E-05 | -1.07369E-06 | 5.61779E-09 | 0 |
| 15 | 0 | -3.98006E-03 | 9.25568E-05 | -2.12771E-06 | 2.98794E-08 | -2.01103E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.24 | mm | 0.00896 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.25 deg | 8 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 7.52683): the printed height is that without distortion.
