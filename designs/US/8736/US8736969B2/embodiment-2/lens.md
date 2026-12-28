# Zoom lens, 23 elements, 10 to 400 mm, f/2.2 to 3.8

- lens: US8736969B2/embodiment-2
- source: US8736969B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 400
- f_number: 2.2 to 3.8
- half_field_deg: 28.81 to 0.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements with spherical surfaces only. The focal length is 10 to 400
mm at f/2.2 to 3.8, with a half field of 28.81 to 0.79 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.2 | 28.81 | 0.65 | 98.29 | 25.66 | 0.1 |
| 2 | 400 | 3.8 | 0.79 | 91.76 | 10.83 | 2.1 | 20 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1060.599 | 3 | 1.83481 / 42.7 | element 1 |
| 2 | 159.61 | 0.87 | air |  |
| 3 | 162.914 | 15.24 | 1.43387 / 95.1 | element 2 |
| 4 | -317.432 | 6.94 | air |  |
| 5 | 175.147 | 14.72 | 1.43387 / 95.1 | element 3 |
| 6 | -405.326 | 0.2 | air |  |
| 7 | 132.722 | 12.06 | 1.43387 / 95.1 | element 4 |
| 8 | 1140.133 | 0.2 | air |  |
| 9 | 92.964 | 11.22 | 1.43387 / 95.1 | element 5 |
| 10 | 240.585 | d10 | air |  |
| 11 | 172.793 | 1 | 1.883 / 40.8 | element 6 |
| 12 | 29.358 | 6.03 | air |  |
| 13 | -69.746 | 0.9 | 1.816 / 46.6 | element 7 |
| 14 | 45.327 | 1.21 | air |  |
| 15 | 68.856 | 5.41 | 1.80809 / 22.8 | element 8 |
| 16 | -49.29 | 0.19 | air |  |
| 17 | -48.523 | 1.1 | 1.816 / 46.6 | element 9 |
| 18 | -572.2 | d18 | air |  |
| 19 | -50.704 | 1.3 | 1.717 / 47.9 | element 10 |
| 20 | 35.266 | 3.07 | 1.84649 / 23.9 | element 11 |
| 21 | 184.392 | d21 | air |  |
| 22 | 385.895 | 5.34 | 1.62041 / 60.3 | element 12 |
| 23 | -46.412 | 0.1 | air |  |
| 24 | 125.973 | 5.38 | 1.497 / 81.5 | element 13 |
| 25 | -149.518 | d25 | air |  |
| 26 | infinity | 0.1 | air | stop |
| 27 | 48.263 | 3.85 | 1.48749 / 70.2 | element 14 |
| 28 | 262.06 | 1.3 | 1.6398 / 34.5 | element 15 |
| 29 | 109.441 | 2.99 | air |  |
| 30 | 39.326 | 8.48 | 1.48749 / 70.2 | element 16 |
| 31 | -44.433 | 1.5 | 1.883 / 40.8 | element 17 |
| 32 | 35.012 | 50 | air |  |
| 33 | -132.306 | 3.56 | 1.48749 / 70.2 | element 18 |
| 34 | -35.583 | 1.56 | air |  |
| 35 | 85.061 | 1.2 | 1.7859 / 44.2 | element 19 |
| 36 | 28.578 | 5.55 | 1.51742 / 52.4 | element 20 |
| 37 | -86.513 | 0.66 | air |  |
| 38 | 53.8 | 5.21 | 1.51742 / 52.4 | element 21 |
| 39 | -43.661 | 1.2 | 1.83481 / 42.7 | element 22 |
| 40 | 58.426 | 1.98 | air |  |
| 41 | 98.989 | 4.05 | 1.48749 / 70.2 | element 23 |
| 42 | -44.946 | 3.8 | air |  |
| 43 | infinity | 33 | 1.60859 / 46.4 |  |
| 44 | infinity | 13.2 | 1.5168 / 64.2 |  |
| 45 | infinity | 8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.81 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 400 | mm | 1.6 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 0.79 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.26234), `ih_2` (calculated 5.63063): the printed height
  is that without distortion.
