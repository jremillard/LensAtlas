# Zoom lens, 12 elements, 12.4 to 29.1 mm, f/4.1 to 6.4

- lens: US12800890B2/example-4
- source: US12800890B2
- example: Numerical Example 4, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 29.1
- f_number: 4.1 to 6.4
- half_field_deg: 47.9 to 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 12 elements and 2 aspheric surfaces. The focal length is 12.4 to 29.1 mm at
f/4.1 to 6.4, with a half field of 47.9 to 25.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 12.4 | 4.1 | 47.9 | 18.82 | 1.88 | 3.22 |
| 2 | 18.7 | 5.13 | 34.5 | 10.1 | 2.57 | 11.26 |
| 3 | 29.1 | 6.4 | 25.2 | 1.38 | 6.15 | 16.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.261 | 1 | 1.83481 / 42.7 | element 1 |
| 2 | 13.074 | 5.81 | air |  |
| 3 | 276.885 | 1 | 1.59282 / 68.6 | element 2 |
| 4 | 15.738 | 2.68 | air |  |
| 5 | 19.172 | 2.44 | 1.85478 / 24.8 | element 3 |
| 6 | 36.771 | 2.82 | air |  |
| 7 | -48.2 | 1 | 1.497 / 81.5 | element 4 |
| 8 | -108.437 | d8 | air |  |
| 9 | -1511.954 | 2.69 | 1.48749 / 70.2 | element 5 |
| 10 | -29.176 | 2.5 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 20.25 | 3.66 | 1.83481 / 42.7 | element 6 |
| 13 | -13.782 | 1.49 | 1.90366 / 31.3 | element 7 |
| 14 | infinity | 5.09 | air |  |
| 15 | 26.812 | 0.9 | 1.804 / 46.5 | element 8 |
| 16 | 8.906 | 4.06 | 1.497 / 81.5 | element 9 |
| 17 | -23.801 | d17 | air |  |
| 18 | -23.372 | 0.8 | 1.60342 / 38 | element 10 |
| 19 | 136.314 | 2.08 | air |  |
| 20 | -13.181 | 2 | 1.5311 / 55.9 | element 11, asphere |
| 21 | -18.384 | d21 | air | asphere |
| 22 | -120 | 4.52 | 1.83481 / 42.7 | element 12 |
| 23 | -27.562 | 11.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | 3.85197E-04 | 2.12676E-06 | -1.6019E-08 |
| 21 | 0 | 3.61567E-04 | 1.65279E-06 | -1.63872E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.71 | mm | 0.0468 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 18.7 | mm | 0.0748 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.71 | mm | 0.0468 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.71 | mm | 0.0468 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
