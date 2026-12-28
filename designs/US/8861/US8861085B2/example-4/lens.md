# Camera lens, 9 elements, 28.59 mm, f/2.86

- lens: US8861085B2/example-4
- source: US8861085B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.59
- f_number: 2.86
- half_field_deg: 37.12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Fixed focal length lens having image
stabilization function and optical apparatus". It has 9 elements and one aspheric surface. The focal
length is 28.59 mm at f/2.86, with a half field of 37.12 degrees.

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
- Half field: 37.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.759 | 3.38 | 1.51633 / 64.1 | element 1 |
| 2 | 114.479 | 0.2 | air |  |
| 3 | 43.822 | 1.5 | 1.62041 / 60.3 | element 2 |
| 4 | 21.579 | 4.5 | air |  |
| 5 | 63.834 | 1.5 | 1.48749 / 70.2 | element 3 |
| 6 | 17.764 | 14.96 | air |  |
| 7 | 26.654 | 4.18 | 1.834 / 37.2 | element 4 |
| 8 | -36.597 | 2.04 | 1.6727 / 32.1 | element 5 |
| 9 | 46.052 | 2.43 | air |  |
| 10 | 196.376 | 2.15 | 1.72916 / 54.7 | element 6 |
| 11 | -106.712 | 1.8 | air |  |
| 12 | infinity | 6.66 | air | stop |
| 13 | -13.039 | 1 | 1.7552 / 27.5 | element 7 |
| 14 | -50.924 | 3.24 | 1.6516 / 58.5 | element 8 |
| 15 | -15.351 | 0.2 | air |  |
| 16 | -102.727 | 3.31 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -21.387 | 38.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -2.36497E-05 | -9.4995E-09 | -9.09637E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.59 | mm | 0.114 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.58 | mm | 0.154 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.12 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `ih` (calculated 21.1425): the printed height is that without distortion.
