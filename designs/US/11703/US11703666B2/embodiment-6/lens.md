# Wide-angle lens, 6 elements, 5.33 mm, f/1.6

- lens: US11703666B2/embodiment-6
- source: US11703666B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.33
- f_number: 1.6
- half_field_deg: 59.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 6
elements and 4 aspheric surfaces. The focal length is 5.33 mm at f/1.6, with a half field of 59.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.19 | 1.24 | 1.8513 / 40.1 | element 1, asphere |
| 2 | 2.996 | 3.257 | air | asphere |
| 3 | -21.075 | 4.8 | 1.6129 / 37.01 | element 2 |
| 4 | -10.369 | 3.025 | air |  |
| 5 | infinity | 1.283 | air | stop |
| 6 | 15.349 | 4.35 | 1.592 / 67.02 | element 3, asphere |
| 7 | -9.148 | 0.414 | air | asphere |
| 8 | 21.443 | 4.69 | 1.603 / 65.46 | element 4 |
| 9 | -9.19 | 0.15 | air |  |
| 10 | -9.349 | 0.7 | 1.7618 / 26.61 | element 5 |
| 11 | 7.758 | 0.357 | air |  |
| 12 | 8.599 | 4.27 | 1.7292 / 54.67 | element 6 |
| 13 | -68.349 | 1 | air |  |
| 14 | infinity | 0.9 | 1.5163 / 64.15 |  |
| 15 | infinity | 3.146 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.0375 | -4.5404E-03 | 1.8782E-04 | -4.3223E-06 | 4.2152E-08 |
| 2 | -2.9909 | 2.5856E-03 | -2.9708E-04 | 2.5203E-05 | -7.3918E-07 |
| 6 | 0 | -2.4765E-04 | -2.7521E-06 | -4.5816E-08 | -3.0895E-09 |
| 7 | 0 | 1.5283E-04 | 8.7627E-07 | -1.768E-07 | 2.5664E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.33 | mm | 0.0213 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.1 deg | 4.46 | mm | 0.0892 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
