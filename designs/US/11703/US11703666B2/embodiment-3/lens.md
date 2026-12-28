# Wide-angle lens, 6 elements, 5.329 mm, f/1.6

- lens: US11703666B2/embodiment-3
- source: US11703666B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.329
- f_number: 1.6
- half_field_deg: 63.08
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 6
elements and 6 aspheric surfaces. The focal length is 5.329 mm at f/1.6, with a half field of 63.08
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
- Half field: 63.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.2 | 1.06 | 1.8513 / 40.1 | element 1, asphere |
| 2 | 3.413 | 2.206 | air | asphere |
| 3 | -17.85 | 6.2 | 1.8081 / 22.76 | element 2 |
| 4 | -10.35 | 0.184 | air |  |
| 5 | infinity | 2.512 | air | stop |
| 6 | 13.875 | 3.73 | 1.592 / 67.02 | element 3, asphere |
| 7 | -8.204 | 0.15 | air | asphere |
| 8 | 17.26 | 3 | 1.7725 / 49.61 | element 4 |
| 9 | -9.88 | 0.7 | 1.8081 / 22.69 | element 5 |
| 10 | 7.81 | 2.565 | air |  |
| 11 | 14.281 | 3.49 | 1.8513 / 40.1 | element 6, asphere |
| 12 | -499.513 | 1 | air | asphere |
| 13 | infinity | 0.9 | 1.5163 / 64.15 |  |
| 14 | infinity | 2.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.56465 | -4.6442E-03 | 2.2679E-04 | -6.2466E-06 | 7.437E-08 |
| 2 | -3.5828 | 3.4297E-03 | -2.692E-04 | 3.0042E-05 | -8.9093E-07 |
| 6 | 0.19441 | -2.9544E-04 | -8.123E-06 | 3.5242E-07 | -1.5261E-08 |
| 7 | -0.04308 | 2.2795E-04 | -4.6133E-06 | 2.5449E-07 | -1.0877E-08 |
| 11 | -0.096812 | -5.77E-04 | 2.1224E-06 | -6.8277E-07 | 2.3953E-08 |
| 12 | -0.00033333 | -1.2341E-03 | 1.2296E-05 | -3.2676E-07 | 1.0563E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3287 | mm | 0.0213 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 63.08 deg | 4.52 | mm | 0.0904 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
