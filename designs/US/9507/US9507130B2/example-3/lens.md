# Zoom lens, 9 elements, 4.64 to 17.82 mm, f/2.04 to 4.72

- lens: US9507130B2/example-3
- source: US9507130B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.64 to 17.82
- f_number: 2.04 to 4.72
- half_field_deg: 41.77 to 12.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus equipped with zoom lens
with bent optical path". It has 9 elements and 6 aspheric surfaces. The focal length is 4.64 to
17.82 mm at f/2.04 to 4.72, with a half field of 41.77 to 12.55 degrees. The table gives 3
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
| 1 | 4.64 | 2.04 | 41.77 | 18.06 | 3.28 | 2.56 | 1.8 |
| 2 | 9.01 | 3.19 | 24.25 | 9.84 | 1.52 | 13.31 | 1.04 |
| 3 | 17.82 | 4.72 | 12.55 | 1.09 | 4.36 | 19.78 | 0.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.285 | 0.7 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 7.275 | 2.39 | air | asphere |
| 3 | infinity | 9.8 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 23.911 | 1.44 | 1.92286 / 18.9 | element 2 |
| 6 | 50.026 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 9.335 | 2.3 | 1.58313 / 59.38 | element 3, asphere |
| 9 | -21.315 | 0.2 | air | asphere |
| 10 | 8.44 | 2.12 | 1.51633 / 64.14 | element 4 |
| 11 | 14.959 | 0.5 | 1.84666 / 23.78 | element 5 |
| 12 | 6.22 | 1.26 | air |  |
| 13 | 435.767 | 0.51 | 1.61772 / 49.81 | element 6 |
| 14 | 10.646 | 2.1 | 1.51633 / 64.14 | element 7 |
| 15 | -13.062 | d15 | air |  |
| 16 | 22.013 | 0.7 | 1.51633 / 64.14 | element 8 |
| 17 | 7.384 | d17 | air | asphere |
| 18 | 23.74 | 2.7 | 1.58313 / 59.38 | element 9 |
| 19 | -10.127 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.17786E-05 | -3.30929E-07 | 1.23452E-08 | -1.72009E-10 |
| 2 | -0.465 | -2.96348E-04 | -4.41306E-07 | -2.63099E-08 | 0 |
| 8 | -0.725 | -2.99334E-05 | -1.72903E-07 | 0 | 0 |
| 9 | 0 | 2.15653E-04 | -1.96806E-06 | 1.36225E-08 | 0 |
| 17 | 0 | -6.32012E-05 | 3.5336E-07 | 2.05889E-09 | 0 |
| 19 | 0 | 1.48095E-03 | -3.95167E-05 | 5.24751E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.64 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.29 | mm | 0.0132 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.77 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.01 | mm | 0.036 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.48 | mm | 0.00992 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 17.82 | mm | 0.0713 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.98 | mm | 0.00891 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 2.45556): printed BF 2.48 agrees with d19+plates/n+0.53
  (2.50) only to rounding; paraxial calc gives 2.46.
- **Doubtful value** `bf_3` (calculated 1.91331): printed BF 1.98 vs d19+plates/n+0.53 = 1.95 and
  paraxial calc 1.91; patent figures not mutually exact.
