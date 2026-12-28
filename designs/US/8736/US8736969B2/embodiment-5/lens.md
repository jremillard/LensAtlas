# Zoom lens, 23 elements, 8 to 136 mm, f/1.9 to 2.44

- lens: US8736969B2/embodiment-5
- source: US8736969B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8 to 136
- f_number: 1.9 to 2.44
- half_field_deg: 34.51 to 2.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 23 elements and one aspheric surface. The focal length is 8 to 136 mm at
f/1.9 to 2.44, with a half field of 34.51 to 2.32 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 1.9 | 34.51 | 0.82 | 47.34 | 5.29 | 0.84 |
| 2 | 136 | 2.44 | 2.32 | 39.69 | 2 | 1.75 | 10.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -160.741 | 2.2 | 1.801 / 35 | element 1 |
| 2 | 1575.477 | 4.57 | air |  |
| 3 | 391.677 | 2.2 | 1.84666 / 23.8 | element 2 |
| 4 | 86.467 | 14.1 | 1.43875 / 94.9 | element 3 |
| 5 | -166.243 | 0.5 | air |  |
| 6 | 225.272 | 7.29 | 1.43387 / 95.1 | element 4 |
| 7 | -250.453 | 5.11 | air |  |
| 8 | 94.264 | 9.24 | 1.72916 / 54.7 | element 5 |
| 9 | -448.372 | 0.15 | air |  |
| 10 | 53.318 | 5.56 | 1.788 / 47.4 | element 6 |
| 11 | 101.757 | d11 | air |  |
| 12 | 239.088 | 1 | 1.83481 / 42.7 | element 7, asphere |
| 13 | 14.185 | 5.69 | air |  |
| 14 | -292.596 | 6.33 | 1.80809 / 22.8 | element 8 |
| 15 | -14.548 | 0.75 | 1.83481 / 42.7 | element 9 |
| 16 | 29.97 | 0.66 | air |  |
| 17 | 21.967 | 5.12 | 1.60342 / 38 | element 10 |
| 18 | -32.149 | 1 | air |  |
| 19 | -20.438 | 0.75 | 1.83481 / 42.7 | element 11 |
| 20 | -66.458 | d20 | air |  |
| 21 | -24.262 | 0.75 | 1.755 / 52.3 | element 12 |
| 22 | 40.422 | 3.23 | 1.84666 / 23.8 | element 13 |
| 23 | -370.179 | d23 | air |  |
| 24 | -70.801 | 3.47 | 1.67003 / 47.2 | element 14 |
| 25 | -25.703 | 0.2 | air |  |
| 26 | 44.707 | 3.9 | 1.48749 / 70.2 | element 15 |
| 27 | -154.148 | d27 | air |  |
| 28 | infinity | 1.34 | air | stop |
| 29 | 90.425 | 5.79 | 1.50127 / 56.5 | element 16 |
| 30 | -32.267 | 1.2 | 1.883 / 40.8 | element 17 |
| 31 | -471.83 | 33 | air |  |
| 32 | 64.432 | 5.22 | 1.497 / 81.5 | element 18 |
| 33 | -43.149 | 0.5 | air |  |
| 34 | -138.707 | 1.4 | 1.834 / 37.2 | element 19 |
| 35 | 27.24 | 5.2 | 1.48749 / 70.2 | element 20 |
| 36 | -366.027 | 2.12 | air |  |
| 37 | 50.056 | 7.49 | 1.50127 / 56.5 | element 21 |
| 38 | -25.415 | 1.4 | 1.883 / 40.8 | element 22 |
| 39 | -120.075 | 1.32 | air |  |
| 40 | 48.467 | 4.97 | 1.51742 / 52.4 | element 23 |
| 41 | -59.348 | 4 | air |  |
| 42 | infinity | 33 | 1.60859 / 46.4 |  |
| 43 | infinity | 13.2 | 1.51633 / 64.2 |  |
| 44 | infinity | 6.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 216.896 | 1.32449E-05 | -3.50256E-08 | 1.29011E-10 | -3.7691E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.89 | mm | 0.0276 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.51 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 136 | mm | 0.544 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.89 | mm | 0.068 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 2.32 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 5.08042): the printed height is that without distortion.
