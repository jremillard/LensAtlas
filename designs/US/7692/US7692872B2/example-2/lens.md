# Zoom lens, 9 elements, 5.13 to 49.07 mm, f/3.4 to 6.04

- lens: US7692872B2/example-2
- source: US7692872B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 49.07
- f_number: 3.4 to 6.04
- half_field_deg: 41.89 to 4.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.13 to 49.07 mm at f/3.4
to 6.04, with a half field of 41.89 to 4.57 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.4 | 41.89 | 0.43 | 15.1 | 3.31 | 4.38 |
| 2 | 8.84 | 4.28 | 24.405 | 4.3 | 10.39 | 7.62 | 4.03 |
| 3 | 15.82 | 4.47 | 13.825 | 9.66 | 7.34 | 12.7 | 3.31 |
| 4 | 27.94 | 5.66 | 7.995 | 13.22 | 4.01 | 19.12 | 3.98 |
| 5 | 49.07 | 6.04 | 4.57 | 19.22 | 1.5 | 20.75 | 3.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.389 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 18.16 | 0.25 | air |  |
| 3 | 19.779 | 2.6 | 1.83215 / 52.64 | element 2 |
| 4 | 143.273 | d4 | air |  |
| 5 | 161.987 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 6.905 | 2.69 | air | asphere |
| 7 | -80.337 | 2.04 | 1.94595 / 17.98 | element 4 |
| 8 | -13.334 | 0.8 | 1.83481 / 42.71 | element 5 |
| 9 | 106.434 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 5.845 | 2.46 | 1.59201 / 67.02 | element 6, asphere |
| 12 | -16.354 | 0.1 | air | asphere |
| 13 | 7.694 | 1.51 | 1.7725 / 49.6 | element 7 |
| 14 | 12.481 | 0.8 | 2.00068 / 25.47 | element 8 |
| 15 | 4.166 | d15 | air |  |
| 16 | 634.377 | 2.66 | 1.7433 / 49.33 | element 9 |
| 17 | -12.596 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.1444E-05 | 1.42313E-06 | 2.33537E-08 | -2.31846E-10 |
| 6 | 0.872 | -1.44875E-04 | -1.9701E-06 | -3.00268E-07 | -2.29344E-09 |
| 9 | 0 | -3.46036E-04 | 4.76351E-07 | 8.87917E-08 | -1.3235E-08 |
| 11 | 0 | -4.81718E-04 | 6.29268E-06 | 4.70679E-08 | 1.43928E-07 |
| 12 | 0 | 6.13589E-04 | 1.28943E-05 | -2.53354E-08 | 2.48912E-07 |
| 17 | 0 | 9.09058E-05 | -1.56385E-06 | 2.75046E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.89 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.87 | mm | 0.0235 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.84 | mm | 0.0354 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.405 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.52 | mm | 0.0221 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 15.82 | mm | 0.0633 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.825 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 27.94 | mm | 0.112 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.995 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.47 | mm | 0.0219 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 49.07 | mm | 0.196 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.57 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.86 | mm | 0.0245 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful value** `bf_5` (calculated 4.83218): printed BF equals the table spaces with plates in
  air (total lens length adds up); the paraxial focus of the rounded data differs slightly.
