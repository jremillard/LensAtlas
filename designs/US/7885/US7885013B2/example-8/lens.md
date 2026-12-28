# Zoom lens, 8 elements, 4.94 to 47.06 mm, f/3.5 to 6

- lens: US7885013B2/example-8
- source: US7885013B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.94 to 47.06
- f_number: 3.5 to 6
- half_field_deg: 41.14 to 4.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 8 aspheric surfaces. The focal length is 4.94 to 47.06 mm at f/3.5
to 6, with a half field of 41.14 to 4.68 degrees. The table gives 5 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.94 | 3.5 | 41.14 | 0.36 | 10.46 | 2.98 | 7.04 | -0.006506 |
| 2 | 8.39 | 4.47 | 24.965 | 2.69 | 7.06 | 8.03 | 6.58 | -0.013453 |
| 3 | 14.4 | 5.15 | 14.625 | 8.2 | 5.31 | 11.42 | 6.21 | -0.01742 |
| 4 | 26.69 | 4.73 | 8.02 | 13.65 | 3.56 | 14.25 | 5.39 | -0.012026 |
| 5 | 47.06 | 6 | 4.68 | 15.58 | 1.37 | 20.9 | 4.58 | 0.011474 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.904 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 15.598 | 3.5 | 1.7432 / 49.34 | element 2 |
| 3 | -364.392 | d3 | air | asphere |
| 4 | -65.692 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 4.791 | 2.33 | air | asphere |
| 6 | 29.098 | 1.54 | 1.94595 / 17.98 | element 4 |
| 7 | -17.375 | 0.6 | 1.83481 / 42.71 | element 5 |
| 8 | 23.863 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 4.239 | 2.7 | 1.497 / 81.54 | element 6, asphere |
| 11 | -11.441 | 0.1 | air | asphere |
| 12 | 6.648 | 0.7 | 2.0017 / 20.64 | element 7 |
| 13 | 4.236 | d13 | air | asphere |
| 14 | -33.457 | 1.5 | 1.7432 / 49.34 | element 8 |
| 15 | -12.642 | 0 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.76629E-06 | -1.37971E-08 | 0 | 0 |
| 4 | 0 | 1.11297E-03 | -5.43425E-05 | 1.17052E-06 | -1.0162E-08 |
| 5 | 0 | 1.54233E-03 | 5.60992E-05 | -3.36931E-06 | -1.08279E-08 |
| 8 | 0 | -7.6793E-04 | -1.87891E-05 | -1.16081E-07 | -8.50836E-10 |
| 10 | 0 | -1.24286E-03 | -7.89741E-05 | -3.23347E-06 | -7.17385E-08 |
| 11 | 0 | -3.26412E-04 | -1.72582E-05 | 1.59265E-06 | -3.09326E-08 |
| 13 | 0 | 1.41264E-03 | 9.83944E-05 | 0 | 0 |
| 15 | 0 | 3E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.94 | mm | 0.0198 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.12 | mm | 0.0325 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.14 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 8.39 | mm | 0.0336 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.65 | mm | 0.0306 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.965 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.28 | mm | 0.0291 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.625 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| f_4 | focal length | position 4 | 26.69 | mm | 0.107 | printed | TABLE-US-00008 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.45 | mm | 0.0258 | printed | TABLE-US-00008 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 8.02 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| f_5 | focal length | position 5 | 47.06 | mm | 0.188 | printed | TABLE-US-00008 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 5.64 | mm | 0.0235 | printed | TABLE-US-00008 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.68 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_5` (calculated 5.67966): printed FB 5.64 against 5.67 from the printed
  spaces and paraxial focus; patent's own numbers.
