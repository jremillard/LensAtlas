# Camera lens, 9 elements, 28.12 mm, f/2.87

- lens: US8861085B2/example-5
- source: US8861085B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.12
- f_number: 2.87
- half_field_deg: 37.58
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Fixed focal length lens having image
stabilization function and optical apparatus". It has 9 elements and one aspheric surface. The focal
length is 28.12 mm at f/2.87, with a half field of 37.58 degrees.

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
- Half field: 37.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.571 | 2.61 | 1.48749 / 70.2 | element 1 |
| 2 | 328.993 | 0.2 | air |  |
| 3 | 41.247 | 1.5 | 1.62041 / 60.3 | element 2 |
| 4 | 21.552 | 12.06 | air |  |
| 5 | 128.134 | 1.5 | 1.51633 / 64.1 | element 3 |
| 6 | 17.488 | 8.48 | air |  |
| 7 | 24.155 | 4.37 | 1.834 / 37.2 | element 4 |
| 8 | -29.326 | 1.6 | 1.72825 / 28.5 | element 5 |
| 9 | 219.691 | 2.11 | air |  |
| 10 | 4173.16 | 1.8 | 1.72916 / 54.7 | element 6 |
| 11 | -135.601 | 2 | air |  |
| 12 | infinity | 6 | air | stop |
| 13 | -15.119 | 1.78 | 1.7552 / 27.5 | element 7 |
| 14 | -204.534 | 3.76 | 1.6516 / 58.5 | element 8 |
| 15 | -17.65 | 0.2 | air |  |
| 16 | -120.626 | 3 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -23.486 | 37.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -2.57033E-05 | -2.05401E-09 | -5.98214E-10 | 2.17418E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.12 | mm | 0.112 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.9 | mm | 0.152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.58 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `ih` (calculated 21.1831): the printed height is that without distortion.
