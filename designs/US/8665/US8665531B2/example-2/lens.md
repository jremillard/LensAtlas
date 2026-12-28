# Zoom lens, 19 elements, 72.49 to 200.68 mm, f/4.63 to 5.42

- lens: US8665531B2/example-2
- source: US8665531B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 72.49 to 200.68
- f_number: 4.63 to 5.42
- half_field_deg: 16.62 to 6.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 19 elements and one
aspheric surface. The focal length is 72.49 to 200.68 mm at f/4.63 to 5.42, with a half field of
16.62 to 6.15 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d19 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.49 | 4.63 | 16.62 | 3.54 | 8.72 | 3.09 | 9.08 | 12.7 | 2.47 |
| 2 | 135.49 | 4.85 | 9.07 | 33.2 | 3.8 | 12.27 | 4.82 | 11.59 | 3.58 |
| 3 | 290.86 | 5.85 | 4.25 | 60.03 | 0.74 | 18.93 | 1.22 | 1.13 | 14.04 |
| 4 | 100.36 | 4.63 | 12.16 | 20.74 | 6.4 | 7.71 | 6.78 | 12.45 | 2.73 |
| 5 | 200.68 | 5.42 | 6.15 | 47.76 | 1.94 | 16.67 | 2.29 | 7.97 | 7.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.85 | air |  |
| 2 | 70.515 | 2.2 | 1.84666 / 23.8 | element 1 |
| 3 | 49.931 | 0.8 | 1.76498 / 15 | element 2 |
| 4 | 52.204 | 10 | 1.497 / 81.6 | element 3 |
| 5 | -1398.871 | 0.15 | air |  |
| 6 | 94.712 | 3.77 | 1.51823 / 59 | element 4 |
| 7 | 207.983 | d7 | air |  |
| 8 | -808.04 | 1.1 | 1.85026 / 32.3 | element 5 |
| 9 | 59.335 | 2.02 | air |  |
| 10 | -51.523 | 0.9 | 1.804 / 46.6 | element 6 |
| 11 | 25.952 | 3.19 | 1.84666 / 23.9 | element 7 |
| 12 | 916.257 | d12 | air |  |
| 13 | 31.224 | 1.3 | 1.80518 / 25.4 | element 8 |
| 14 | 19.887 | 5.87 | 1.58313 / 59.4 | element 9 |
| 15 | -66.502 | 1 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | -23.065 | 1.9 | 1.58913 / 61.1 | element 10 |
| 18 | 32.834 | 2.56 | 1.80518 / 25.4 | element 11 |
| 19 | 120.624 | d19 | air |  |
| 20 | -396.032 | 3.83 | 1.58313 / 59.4 | element 12 |
| 21 | -25.98 | 0.15 | air |  |
| 22 | 86.853 | 5.16 | 1.48749 / 70.2 | element 13 |
| 23 | -23.136 | 1 | 1.84666 / 23.9 | element 14 |
| 24 | -58.442 | 0.15 | air |  |
| 25 | 34.725 | 3.64 | 1.56384 / 60.7 | element 15 |
| 26 | -358.624 | d26 | air |  |
| 27 | -183.421 | 1.1 | 1.83481 / 42.7 | element 16 |
| 28 | 31.077 | 1.43 | air |  |
| 29 | 79.321 | 4.38 | 1.80518 / 25.4 | element 17 |
| 30 | -27.814 | 1.1 | 1.83481 / 42.7 | element 18 |
| 31 | 47.494 | d31 | air |  |
| 32 | 38.31 | 3.53 | 1.51742 / 52.4 | element 19 |
| 33 | 67.143 | 40.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 1.64081E-06 | -4.9894E-09 | -1.1979E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.49 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.5 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.62 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 135.49 | mm | 0.542 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.5 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.07 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 290.86 | mm | 1.16 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.5 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.25 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 100.36 | mm | 0.401 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 40.5 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 12.16 deg, position 4 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 200.68 | mm | 0.803 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 40.5 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 6.15 deg, position 5 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.2743), `ih_3` (calculated 22.2748), `ih_5` (calculated
  22.3432): the printed height is that without distortion.
