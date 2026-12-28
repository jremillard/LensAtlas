# Camera lens, 7 elements, 35.48 mm, f/2.05

- lens: US8861085B2/example-7
- source: US8861085B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.48
- f_number: 2.05
- half_field_deg: 31.37
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Fixed focal length lens having image
stabilization function and optical apparatus". It has 7 elements and one aspheric surface. The focal
length is 35.48 mm at f/2.05, with a half field of 31.37 degrees.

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
- Half field: 31.37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.691 | 1.5 | 1.51633 / 64.1 | element 1 |
| 2 | 18.94 | 13.83 | air |  |
| 3 | infinity | 5.38 | air |  |
| 4 | 31.052 | 12.52 | 1.7725 / 49.6 | element 2 |
| 5 | -25.943 | 1.49 | 1.6398 / 34.5 | element 3 |
| 6 | -122.37 | 1.99 | air |  |
| 7 | infinity | 2.61 | air | stop |
| 8 | 226.185 | 1.15 | 1.7725 / 49.6 | element 4 |
| 9 | 79.775 | 6.46 | air |  |
| 10 | -16.669 | 1.47 | 1.69895 / 30.1 | element 5 |
| 11 | 74.368 | 4.97 | 1.804 / 46.6 | element 6 |
| 12 | -21.842 | 0.2 | air |  |
| 13 | -112.086 | 2.7 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -42.096 | 37.76 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -1.61591E-05 | -1.80077E-08 | -7.62243E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.48 | mm | 0.142 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.76 | mm | 0.151 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.37 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
