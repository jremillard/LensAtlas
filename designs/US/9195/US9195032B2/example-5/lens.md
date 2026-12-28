# Zoom lens, 9 elements, 4.66 to 17.84 mm, f/2.04 to 4.74

- lens: US9195032B2/example-5
- source: US9195032B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.66 to 17.84
- f_number: 2.04 to 4.74
- half_field_deg: 41.63 to 12.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus equipped with zoom lens
with bent optical path". It has 9 elements and 6 aspheric surfaces. The focal length is 4.66 to
17.84 mm at f/2.04 to 4.74, with a half field of 41.63 to 12.57 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.66 | 2.04 | 41.63 | 18.05 | 3.25 | 2.6 | 1.82 |
| 2 | 9.03 | 3.2 | 24.26 | 9.83 | 1.49 | 13.34 | 1.05 |
| 3 | 17.84 | 4.74 | 12.575 | 1.1 | 4.31 | 19.81 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.51 | 0.7 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 7.237 | 2.39 | air | asphere |
| 3 | infinity | 9.8 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 24.395 | 1.42 | 1.92286 / 18.9 | element 2 |
| 6 | 53.426 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 9.381 | 2.31 | 1.58313 / 59.38 | element 3, asphere |
| 9 | -21.518 | 0.2 | air | asphere |
| 10 | 8.407 | 2.12 | 1.51633 / 64.14 | element 4 |
| 11 | 14.279 | 0.5 | 1.84666 / 23.78 | element 5 |
| 12 | 6.264 | 1.25 | air |  |
| 13 | 467.915 | 0.5 | 1.58313 / 59.38 | element 6 |
| 14 | 7.691 | 2 | 1.497 / 81.54 | element 7 |
| 15 | -12.607 | d15 | air |  |
| 16 | 21.992 | 0.7 | 1.51633 / 64.14 | element 8 |
| 17 | 7.383 | d17 | air | asphere |
| 18 | 21.746 | 3.02 | 1.58313 / 59.38 | element 9 |
| 19 | -10.431 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.04381E-05 | 1.69477E-07 | -3.87833E-09 | -1.36632E-11 |
| 2 | -0.492 | -2.91981E-04 | 7.67946E-08 | -3.49219E-08 | 0 |
| 8 | -0.344 | -9.23458E-05 | 1.87782E-07 | 0 | 0 |
| 9 | 0 | 2.09424E-04 | -1.23347E-06 | 1.33931E-08 | 0 |
| 17 | 0 | -7.90656E-05 | 2.39362E-06 | -2.08011E-07 | 0 |
| 19 | 0 | 1.40524E-03 | -3.31802E-05 | 3.67016E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.66 | mm | 0.0186 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.15 | mm | 0.0126 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.63 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.03 | mm | 0.0361 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.35 | mm | 0.0094 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.26 deg, position 2 | 4.16 | mm | 0.0832 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.84 | mm | 0.0714 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.82 | mm | 0.00892 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.575 deg, position 3 | 4.16 | mm | 0.0832 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_3` (calculated 1.80412): printed BF does not follow exactly from the
  2-decimal table spaces (paraxial focus differs by 0.01-0.05).
