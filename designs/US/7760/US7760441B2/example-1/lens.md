# Zoom lens, 8 elements, 6.46 to 31.25 mm, f/3.7 to 5.89

- lens: US7760441B2/example-1
- source: US7760441B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.46 to 31.25
- f_number: 3.7 to 5.89
- half_field_deg: 32.39 to 6.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.46 to 31.25 mm at f/3.7
to 5.89, with a half field of 32.39 to 6.94 degrees. The table gives 5 positions.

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
| 1 | 6.46 | 3.7 | 32.39 | 0.41 | 8.59 | 2.95 | 4.14 |
| 2 | 9.42 | 4.69 | 22.85 | 1.5 | 6.91 | 8.12 | 2.81 |
| 3 | 14.09 | 5.04 | 15.14 | 5.13 | 4.68 | 9 | 3.91 |
| 4 | 21.02 | 5.51 | 10.19 | 8.49 | 3.25 | 11.15 | 3.51 |
| 5 | 31.25 | 5.89 | 6.94 | 11.16 | 1.4 | 12.74 | 3.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.348 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 13.468 | 3.07 | 1.58233 / 59.3 | element 2 |
| 3 | -46.885 | d3 | air | asphere |
| 4 | -14.693 | 0.7 | 1.52542 / 55.78 | element 3, asphere |
| 5 | 8.596 | 2.36 | air | asphere |
| 6 | -7.064 | 0.41 | 1.61772 / 49.81 | element 4 |
| 7 | 32.985 | 1.21 | 1.92286 / 18.9 | element 5 |
| 8 | -32.985 | d8 | air |  |
| 9 | infinity | -0.1 | air | stop |
| 10 | 5.318 | 2.41 | 1.58233 / 59.3 | element 6, asphere |
| 11 | -9.464 | 0.34 | air | asphere |
| 12 | 6.861 | 1.48 | 1.92286 / 18.9 | element 7 |
| 13 | 3.451 | d13 | air |  |
| 14 | 19.426 | 2.47 | 1.52542 / 55.78 | element 8, asphere |
| 15 | -16.727 | d15 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.273 | 1.02528E-05 | 2.23537E-07 | -6.92546E-09 | 6.31578E-11 |
| 4 | -71.439 | 3.06012E-04 | 2.11113E-05 | -1.01947E-06 | 1.38358E-08 |
| 5 | 0.975 | 2.34067E-03 | -1.70768E-04 | 1.65358E-05 | -5.19352E-07 |
| 10 | -4.225 | 1.73712E-03 | -2.15108E-04 | 7.54343E-07 | 6.66853E-09 |
| 11 | 5.493 | 7.36536E-04 | -8.38739E-05 | 5.33716E-07 | 5.34934E-10 |
| 14 | -80.176 | 1.25061E-03 | -5.40302E-05 | 1.77633E-06 | -2.69508E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.39 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.87 | mm | 0.0235 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.42 | mm | 0.0377 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.85 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.58 | mm | 0.0183 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 14.09 | mm | 0.0564 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.14 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.67 | mm | 0.0227 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 21.02 | mm | 0.0841 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 10.19 deg, position 4 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.27 | mm | 0.0211 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 31.25 | mm | 0.125 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 6.94 deg, position 5 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 5.08 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful values** `bf_2` (calculated 4.54507), `bf_3` (calculated 5.6413), `bf_4` (calculated
  5.23079): printed BF equals the table spaces with plates as thickness/index (total lens length
  adds up); the paraxial focus of the printed data differs slightly.
