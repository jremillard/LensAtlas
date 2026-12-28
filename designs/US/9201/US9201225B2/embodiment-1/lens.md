# Zoom lens, 7 elements, 5.05 to 18.25 mm, f/1.91 to 5.85

- lens: US9201225B2/embodiment-1
- source: US9201225B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 18.25
- f_number: 1.91 to 5.85
- half_field_deg: 33.73 to 11.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 5.05 to 18.25 mm
at f/1.91 to 5.85, with a half field of 33.73 to 11.99 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d5 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 1.91 | 33.73 | 3.5 | 11.5 | 3.34 | 2.9 |
| 2 | 10.29 | 4.09 | 20.63 | 5.28 | 0.5 | 10.13 | 2.8 |
| 3 | 18.25 | 5.85 | 11.99 | 1.42 | 0.5 | 20.32 | 2.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89882.247 | 1.1 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 5.48 | 2.21 | air | asphere |
| 3 | 10.461 | 1.6 | 1.94595 / 18 | element 2 |
| 4 | 21.049 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 6.649 | 2.3 | 1.7433 / 49.3 | element 3, asphere |
| 7 | 195.77 | 0.17 | air | asphere |
| 8 | 5.668 | 1.65 | 1.51633 / 64.1 | element 4 |
| 9 | 40.094 | 0.5 | 1.80518 / 25.4 | element 5 |
| 10 | 3.904 | 2.64 | air |  |
| 11 | 12.109 | 1.4 | 1.72 / 50.2 | element 6 |
| 12 | 397.545 | 0.29 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 13.22 | 1.7 | 1.48749 / 70.2 | element 7 |
| 15 | -333.999 | d15 | air |  |
| 16 | infinity | 0.84 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -2.24468E-04 | 6.41337E-06 | -5.15297E-08 | -2.13056E-10 |
| 2 | -2.26664 | 9.33605E-04 | -2.01163E-05 | 9.37294E-07 | -1.63131E-08 |
| 6 | -0.120723 | -1.0787E-04 | 1.70602E-06 | 7.62863E-08 | 1.7134E-08 |
| 7 | 2327.95 | 1.21576E-04 | 2.00095E-06 | 6.73308E-07 | -1.26149E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.95 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.73 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.29 | mm | 0.0412 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.85 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.63 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 18.25 | mm | 0.073 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.99 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `ih_2` (calculated 3.73578): the printed height is that without distortion.
