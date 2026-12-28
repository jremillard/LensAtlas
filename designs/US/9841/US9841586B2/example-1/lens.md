# Camera lens, 7 elements, 25.875 mm, f/1.76

- lens: US9841586B2/example-1
- source: US9841586B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.875
- f_number: 1.76
- half_field_deg: 22.68
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, interchangeable lens apparatus, and camera system". It has 7 elements and 7
aspheric surfaces. The focal length is 25.875 mm at f/1.76, with a half field of 22.68 degrees.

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
- Half field: 22.6837 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.8257 | 5.317 | 1.90366 / 31.3 | element 1 |
| 2 | 66.5137 | 2.0578 | air |  |
| 3 | 96.7428 | 2 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 9.1284 | 11.4976 | air | asphere |
| 5 | infinity | 3.5147 | air | stop |
| 6 | -25.3844 | 1.2 | 1.6355 / 23.9 | element 3, asphere |
| 7 | 83.3449 | 0.7252 | air |  |
| 8 | 55.2884 | 4.8843 | 1.72916 / 54.7 | element 4 |
| 9 | -17.1009 | 0.15 | air |  |
| 10 | 35.67 | 5.9863 | 1.52996 / 55.8 | element 5, asphere |
| 11 | -22.1954 | 1.9 | air | asphere |
| 12 | -149.8045 | 2 | 1.6355 / 23.9 | element 6, asphere |
| 13 | 12.6184 | 9.059 | air | asphere |
| 14 | 48.7106 | 6.0779 | 1.84666 / 23.8 | element 7 |
| 15 | -35.3499 | 11.43 | air |  |
| 16 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.000149 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.95207E-05 | -9.8121E-08 | 2.7145E-10 | 0 | 0 |
| 4 | 0 | 1.69672E-06 | 9.39629E-08 | -5.08386E-09 | 0 | 0 |
| 6 | 0 | -1.15216E-04 | 5.29641E-08 | -2.99237E-10 | 0 | 0 |
| 10 | 0 | 1.38272E-05 | -9.10686E-08 | 1.0282E-09 | -5.48203E-12 | 0 |
| 11 | 0 | 1.7202E-05 | 1.5135E-07 | 0 | 0 | 0 |
| 12 | 0.00000000000000228019 | 6.80547E-06 | -5.02168E-07 | 4.09336E-09 | -1.25341E-11 | 2.28019E-15 |
| 13 | -0.636846 | 2.38781E-05 | -8.31023E-07 | 6.38516E-09 | -2.15468E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.8748 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.00013 | mm | 0.0129 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.6837 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 11.0778): the printed height is that without distortion.
