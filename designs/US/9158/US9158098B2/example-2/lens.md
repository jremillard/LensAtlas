# Zoom lens, 11 elements, 4.55 to 130.99 mm, f/3.08 to 6.91

- lens: US9158098B2/example-2
- source: US9158098B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 130.99
- f_number: 3.08 to 6.91
- half_field_deg: 41.55 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and zoom lens used in
image pickup apparatus". It has 11 elements and 6 aspheric surfaces. The focal length is 4.55 to
130.99 mm at f/3.08 to 6.91, with a half field of 41.55 to 1.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.08 | 41.55 | 0.34 | 17.28 | 2.26 | 3.27 | 7.41 |
| 2 | 24.41 | 5.15 | 9.25 | 15.18 | 4.89 | 11.22 | 5.17 | 4.69 |
| 3 | 130.99 | 6.91 | 1.8 | 26.33 | 0.5 | 7.33 | 19.85 | 1.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.79 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 21.924 | 0.1 | air |  |
| 3 | 22.233 | 3.55 | 1.43875 / 94.93 | element 2 |
| 4 | -104.089 | 0.15 | air |  |
| 5 | 20.468 | 2.93 | 1.59282 / 68.63 | element 3 |
| 6 | 194.731 | d6 | air |  |
| 7 | 40.248 | 0.4 | 1.883 / 40.76 | element 4 |
| 8 | 5.841 | 2.63 | air |  |
| 9 | -7.633 | 0.45 | 1.74156 / 49.21 | element 5, asphere |
| 10 | 29.063 | 0.45 | air | asphere |
| 11 | 22.92 | 1.46 | 1.94595 / 17.98 | element 6 |
| 12 | -30.99 | d12 | air |  |
| 13 | infinity | 0.66 | air | stop |
| 14 | 5.675 | 1.99 | 1.58313 / 59.46 | element 7, asphere |
| 15 | -366.065 | 0.5 | air | asphere |
| 16 | 14.038 | 0.82 | 1.91082 / 35.25 | element 8 |
| 17 | 4.048 | 2.4 | 1.48749 / 70.23 | element 9 |
| 18 | -13.571 | d18 | air |  |
| 19 | -35.83 | 0.43 | 1.51633 / 64.14 | element 10 |
| 20 | 9.415 | d20 | air |  |
| 21 | 25.415 | 1.69 | 1.4971 / 81.56 | element 11, asphere |
| 22 | -12.042 | d22 | air | asphere |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 4.22776E-04 | -5.36808E-05 | 4.37478E-06 | -1.06838E-07 |
| 10 | 0 | 3.22877E-04 | -5.49769E-05 | 4.74077E-06 | -1.21176E-07 |
| 14 | 0 | -1.41008E-04 | -1.53643E-05 | 2.73442E-07 | 3.23009E-09 |
| 15 | 0 | 5.45234E-04 | -1.85978E-05 | 6.4669E-07 | 3.43566E-09 |
| 21 | 0 | -3.24708E-04 | 8.45115E-06 | -1.60315E-07 | 5.05996E-09 |
| 22 | 0 | -1.62401E-04 | 7.9628E-06 | -1.93649E-07 | 5.85825E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.55 deg, position 1 | 3.53 | mm | 0.0706 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.41 | mm | 0.0976 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 130.99 | mm | 0.524 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
