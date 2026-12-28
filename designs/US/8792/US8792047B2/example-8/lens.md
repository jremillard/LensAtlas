# Zoom lens, 13 elements, 4.42 to 140 mm, f/3.5 to 5.98

- lens: US8792047B2/example-8
- source: US8792047B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 140
- f_number: 3.5 to 5.98
- half_field_deg: 37.01 to 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 4.42 to 140 mm
at f/3.5 to 5.98, with a half field of 37.01 to 1.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 3.5 | 37.01 | 0.78 | 29.21 | 10.34 | 2.18 | 3.32 | 8.22 |
| 2 | 13.4 | 4.2 | 16.13 | 11.82 | 12.36 | 0.99 | 5.53 | 4.42 | 13.88 |
| 3 | 140 | 5.98 | 1.59 | 54.64 | 0.99 | 0.45 | 7.62 | 19.39 | 6.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.198 | 1.65 | 1.8061 / 33.3 | element 1 |
| 2 | 43.523 | 4.27 | 1.497 / 81.5 | element 2 |
| 3 | -479.207 | 0.18 | air |  |
| 4 | 43.25 | 3.23 | 1.60311 / 60.6 | element 3 |
| 5 | 269.552 | d5 | air |  |
| 6 | 148.149 | 0.85 | 1.883 / 40.8 | element 4 |
| 7 | 8.622 | 4.51 | air |  |
| 8 | -30.162 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 29.416 | 0.2 | air |  |
| 10 | 17.772 | 2.04 | 1.92286 / 18.9 | element 6 |
| 11 | 153.705 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.42 | 2.77 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -114.449 | 1.96 | air | asphere |
| 15 | 47.072 | 0.6 | 1.64769 / 33.8 | element 8 |
| 16 | 9.324 | 0.35 | air |  |
| 17 | 14.499 | 0.7 | 1.84666 / 23.9 | element 9 |
| 18 | 11.939 | 1.88 | 1.51633 / 64.1 | element 10 |
| 19 | -21.144 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 74.328 | 0.7 | 1.48749 / 70.2 | element 11 |
| 22 | 13.662 | d22 | air |  |
| 23 | 17.336 | 2.09 | 1.83481 / 42.7 | element 12 |
| 24 | -66.281 | 0.6 | 1.94595 / 18 | element 13 |
| 25 | 112.658 | d25 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.235062 | -2.53973E-05 | 1.44411E-07 | 3.99784E-09 | 2.62605E-10 |
| 14 | -115.907 | 1.05998E-04 | 2.39812E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.75 | mm | 0.039 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.01 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 13.4 | mm | 0.0536 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.41 | mm | 0.0616 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.13 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.61 | mm | 0.07 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.59 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.88933): the printed height is that without distortion.
