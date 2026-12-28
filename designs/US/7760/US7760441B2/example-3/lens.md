# Zoom lens, 8 elements, 6.45 to 30.99 mm, f/3.8 to 5.71

- lens: US7760441B2/example-3
- source: US7760441B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.45 to 30.99
- f_number: 3.8 to 5.71
- half_field_deg: 32.35 to 7.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 8 elements and 7 aspheric surfaces. The focal length is 6.45 to 30.99 mm at f/3.8
to 5.71, with a half field of 32.35 to 7.02 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.8 | 32.35 | 0.39 | 10.12 | 4.14 | 3.88 |
| 2 | 9.44 | 4.65 | 23.01 | 1.3 | 7.32 | 8.02 | 3.59 |
| 3 | 13.88 | 4.84 | 15.27 | 5.5 | 5.28 | 8.51 | 4.18 |
| 4 | 20.73 | 5.34 | 10.33 | 8.66 | 3.72 | 11.02 | 3.44 |
| 5 | 30.99 | 5.71 | 7.02 | 11.15 | 1.4 | 12.66 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.036 | 0.7 | 1.84666 / 23.78 | element 1 |
| 2 | 14.064 | 3.33 | 1.58313 / 59.38 | element 2 |
| 3 | -45.329 | d3 | air | asphere |
| 4 | -18.628 | 0.7 | 1.52542 / 55.78 | element 3, asphere |
| 5 | 9.064 | 2.18 | air | asphere |
| 6 | -11.292 | 0.55 | 1.741 / 52.64 | element 4 |
| 7 | 22.629 | 1.26 | 1.92286 / 18.9 | element 5 |
| 8 | -103.658 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 3.621 | 1.9 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -12.057 | 0.39 | air | asphere |
| 12 | 9.689 | 0.6 | 1.60687 / 27.03 | element 7 |
| 13 | 2.733 | d13 | air | asphere |
| 14 | 18.299 | 2.3 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -21.127 | d15 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -15.332 | -1.88932E-06 | 1.7031E-07 | -2.61058E-09 | 2.32345E-11 |
| 4 | -38.248 | 5.19477E-04 | -7.34006E-06 | 1.90845E-08 | 1.82324E-10 |
| 5 | 1.559 | 7.231E-04 | 7.91893E-06 | 3.94183E-08 | -2.48833E-10 |
| 10 | -2.245 | 4.5766E-03 | 5.9772E-05 | -2.12712E-09 | 1.45359E-11 |
| 11 | -35.219 | 2.68117E-03 | -4.9547E-05 | -3.64104E-09 | 2.57477E-11 |
| 13 | 0.239 | -5.63287E-03 | 1.48575E-05 | -1.10759E-09 | 1.06832E-10 |
| 14 | -12.385 | 4.09059E-04 | -1.6153E-06 | 3.70838E-08 | 4.60643E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.35 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.63 | mm | 0.0225 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.44 | mm | 0.0378 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.01 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.33 | mm | 0.0213 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 13.88 | mm | 0.0555 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.27 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.94 | mm | 0.0238 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 20.73 | mm | 0.0829 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 10.33 deg, position 4 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.19 | mm | 0.0208 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 30.99 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 7.02 deg, position 5 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 5.02 | mm | 0.0201 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful values** `bf_2` (calculated 5.35912), `bf_4` (calculated 5.21489), `bf_5` (calculated
  5.04451): printed BF equals the table spaces with plates as thickness/index (total lens length
  adds up); the paraxial focus of the printed data differs slightly.
