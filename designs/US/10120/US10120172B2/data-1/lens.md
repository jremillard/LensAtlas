# Camera lens, 10 elements, 36.1 mm, f/2.92

- lens: US10120172B2/data-1
- source: US10120172B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.1
- f_number: 2.92
- half_field_deg: 20.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 36.1 mm at
f/2.92, with a half field of 20.73 degrees.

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
- Half field: 20.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.165 | 2.48 | 1.85478 / 24.8 | element 1 |
| 2 | 3300.513 | 1 | 1.48749 / 70.2 | element 2 |
| 3 | 10.582 | 5.9 | air |  |
| 4 | infinity | 2.59 | air |  |
| 5 | -125.841 | 2.25 | 1.804 / 46.6 | element 3 |
| 6 | -37.952 | 4.58 | air |  |
| 7 | -15.269 | 0.9 | 1.85478 / 24.8 | element 4 |
| 8 | 59.19 | 4.63 | 1.7859 / 44.2 | element 5 |
| 9 | -19.645 | 0.18 | air |  |
| 10 | 40.662 | 5.98 | 1.58313 / 59.4 | element 6, asphere |
| 11 | -17.849 | 0.5 | air | asphere |
| 12 | infinity | 3.08 | air | stop |
| 13 | -98.208 | 2.15 | 1.95906 / 17.5 | element 7 |
| 14 | -23.966 | 0.5 | 1.8061 / 33.3 | element 8 |
| 15 | 21.148 | 5.43 | air |  |
| 16 | infinity | 12.37 | air |  |
| 17 | 99.857 | 7.67 | 1.62299 / 58.2 | element 9 |
| 18 | -19.603 | 1.1 | 1.6727 / 32.1 | element 10 |
| 19 | -33.023 | 35.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -9.11209E-06 | -7.29675E-08 | 6.7726E-10 |
| 11 | 0 | 2.71641E-05 | -5.37377E-08 | 7.10081E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.1 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 35.46 | mm | 0.142 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.73 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 13.3728): the printed height is that without distortion.
