# Zoom lens, 8 elements, 4.7 to 18.06 mm, f/2.05 to 4.8

- lens: US9195032B2/example-1
- source: US9195032B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 18.06
- f_number: 2.05 to 4.8
- half_field_deg: 41.39 to 12.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus equipped with zoom lens
with bent optical path". It has 8 elements and 5 aspheric surfaces. The focal length is 4.7 to 18.06
mm at f/2.05 to 4.8, with a half field of 41.39 to 12.43 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 2.05 | 41.39 | 18.2 | 3.95 | 2.78 | 1.47 |
| 2 | 9.12 | 3.24 | 24.2 | 10.25 | 1.21 | 14.18 | 0.74 |
| 3 | 18.06 | 4.8 | 12.43 | 1.1 | 3.45 | 21.33 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.526 | 0.7 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 7.498 | 2.23 | air | asphere |
| 3 | infinity | 9.8 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 27.031 | 1.45 | 1.92286 / 18.9 | element 2 |
| 6 | 81.054 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 9.321 | 3.5 | 1.7432 / 49.34 | element 3, asphere |
| 9 | -98.055 | 0.2 | air | asphere |
| 10 | 9.334 | 2.22 | 1.48749 / 70.23 | element 4 |
| 11 | 46.784 | 0.5 | 1.80518 / 25.42 | element 5 |
| 12 | 6.043 | 0.84 | air |  |
| 13 | 14.563 | 1.46 | 1.497 / 81.54 | element 6 |
| 14 | -23.024 | d14 | air |  |
| 15 | 22.137 | 0.7 | 1.51633 / 64.14 | element 7 |
| 16 | 7.708 | d16 | air |  |
| 17 | 38.89 | 1.94 | 1.58313 / 59.38 | element 8 |
| 18 | -8.453 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.4 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.58944E-04 | 3.91965E-06 | -7.18057E-08 | 4.25832E-10 |
| 2 | -0.263 | -4.46951E-04 | 2.60829E-06 | -9.25769E-08 | 0 |
| 8 | -0.011 | -6.45266E-05 | 1.49707E-07 | 9.85869E-09 | 0 |
| 9 | 0 | 1.48007E-04 | 1.88272E-07 | 2.47339E-08 | 0 |
| 18 | 0 | 2.04507E-03 | -5.5076E-05 | 7.16731E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.39 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.12 | mm | 0.0365 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.02 | mm | 0.00808 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.2 deg, position 2 | 4.16 | mm | 0.0832 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 18.06 | mm | 0.0722 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.43 deg, position 3 | 4.16 | mm | 0.0832 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_2` (calculated 2.00915): printed BF does not follow exactly from the
  2-decimal table spaces (paraxial focus differs by 0.01-0.05).
