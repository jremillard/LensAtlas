# Camera lens, 8 elements, 23 mm, f/2.03

- lens: US9247134B2/example-2
- source: US9247134B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23
- f_number: 2.03
- half_field_deg: 31.69
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KONICA MINOLTA, INC. from the patent "Wide-angle lens system, image sensing optical
device and digital apparatus". It has 8 elements and 2 aspheric surfaces. The focal length is 23 mm
at f/2.03, with a half field of 31.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.691 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.596 | 1.5 | 1.48749 / 70.45 | element 1 |
| 2 | 10.15 | 10.01 | air |  |
| 3 | -12.751 | 4.433 | 1.83481 / 42.72 | element 2 |
| 4 | -16.744 | 0.2 | air |  |
| 5 | 40.069 | 1.2 | 1.84666 / 23.78 | element 3 |
| 6 | 17.945 | 4.813 | 1.8042 / 46.49 | element 4 |
| 7 | -32.648 | 0.8 | air |  |
| 8 | infinity | 3.085 | air | stop |
| 9 | -61.346 | 0.8 | 1.497 / 81.61 | element 5 |
| 10 | 21.542 | 6.113 | air |  |
| 11 | 17.871 | 5.619 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -23.948 | 0.2 | air | asphere |
| 13 | 28.992 | 0.8 | 1.7552 / 27.52 | element 7 |
| 14 | 12.38 | 2.389 | 1.497 / 81.61 | element 8 |
| 15 | 16.954 | 20.038 | air |  |
| 16 | infinity | 3 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.001594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -3.46388E-05 | 2.55063E-09 | 0 |
| 12 | 0 | 3.20873E-05 | -3.04654E-08 | 3.0772E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23 | mm | 0.092 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.691 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 13.1543): the printed height is that without distortion.
