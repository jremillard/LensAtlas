# Camera lens, 10 elements, 55.42 mm, f/1.45

- lens: US9235025B2/example-3
- source: US9235025B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55.42
- f_number: 1.45
- half_field_deg: 21.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Imaging optical system and image pickup
apparatus including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 55.42
mm at f/1.45, with a half field of 21.33 degrees.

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
- Half field: 21.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.053 | 5.48 | 1.854 / 40.4 | element 1 |
| 2 | -177.868 | 1.44 | air | asphere |
| 3 | -89.439 | 1.3 | 1.80809 / 22.8 | element 2 |
| 4 | 104.212 | 0.74 | air |  |
| 5 | 83.91 | 5.52 | 1.883 / 40.8 | element 3 |
| 6 | -91.963 | 0.48 | air |  |
| 7 | 199.53 | 3.16 | 1.80809 / 22.8 | element 4 |
| 8 | -75.997 | 1.6 | 1.7725 / 49.6 | element 5 |
| 9 | 32.008 | 11.19 | air | asphere |
| 10 | infinity | 1.5 | air | stop |
| 11 | 262.122 | 5.01 | 1.804 / 46.6 | element 6 |
| 12 | -26.706 | 1.2 | 1.69895 / 30.1 | element 7 |
| 13 | 64.679 | 8.08 | air |  |
| 14 | -15.491 | 1.5 | 1.85478 / 24.8 | element 8 |
| 15 | -61.957 | 6.35 | 1.883 / 40.8 | element 9 |
| 16 | -20.907 | 0.15 | air |  |
| 17 | 134.693 | 5.51 | 1.854 / 40.4 | element 10 |
| 18 | -54.17 | 40.24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.13244E-06 | -2.33779E-09 | 5.23767E-12 | -4.15074E-15 | 0 |
| 9 | 0 | 2.14399E-06 | -1.36148E-08 | 1.72068E-10 | -7.81277E-13 | 1.01527E-15 |
| 18 | 0 | 1.02853E-06 | 1.97165E-09 | -4.66405E-12 | 4.24595E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55.42 | mm | 0.222 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 40.24 | mm | 0.161 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.33 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
