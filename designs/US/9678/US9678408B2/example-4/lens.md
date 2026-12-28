# Zoom lens, 12 elements, 15.62 to 42.97 mm, f/2.5 to 2.88

- lens: US9678408B2/example-4
- source: US9678408B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.62 to 42.97
- f_number: 2.5 to 2.88
- half_field_deg: 35.65 to 17.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 15.62 to 42.97
mm at f/2.5 to 2.88, with a half field of 35.65 to 17.63 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d7 | d12 | d15 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.62 | 2.5 | 35.65 | 24.56 | 0.09 | 1.52 | 0.28 | 1.95 | 3.18 | 13.14 |
| 2 | 29.46 | 2.88 | 24.22 | 2.6 | 4.8 | 1.28 | 2.49 | 4.51 | 5.32 | 17.03 |
| 3 | 42.97 | 2.88 | 17.63 | 0.95 | 0.09 | 0.39 | 7.44 | 6.32 | 2.97 | 20.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.757 | 1.73 | 1.72593 / 54 | element 1, asphere |
| 2 | 16.634 | 4.36 | air |  |
| 3 | -845.569 | 0.99 | 1.85135 / 40.1 | element 2, asphere |
| 4 | 41.806 | 0.39 | air |  |
| 5 | 38.97 | 1.48 | 1.94595 / 18 | element 3 |
| 6 | 91.513 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 22.484 | 2.42 | 1.83635 / 40.4 | element 4, asphere |
| 9 | 70.946 | 1.28 | air |  |
| 10 | 28.848 | 3.39 | 1.83556 / 42.7 | element 5 |
| 11 | -69.857 | 1.4 | 1.85478 / 24.8 | element 6 |
| 12 | 53.498 | d12 | air |  |
| 13 | 20.045 | 0.69 | 1.83862 / 35.3 | element 7 |
| 14 | 9.968 | 7.17 | 1.61385 / 60.6 | element 8 |
| 15 | -50.851 | d15 | air |  |
| 16 | -44.516 | 2.49 | 1.728 / 28.5 | element 9 |
| 17 | -8.679 | 0.59 | 1.79389 / 30.4 | element 10 |
| 18 | 25.617 | d18 | air | asphere |
| 19 | 41.856 | 3.72 | 1.83662 / 42.9 | element 11 |
| 20 | -31.671 | d20 | air |  |
| 21 | -49.442 | 0.68 | 1.497 / 81.5 | element 12 |
| 22 | 44.324 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -9.74919E-06 | -6.24164E-09 | 2.0832E-10 | -3.58322E-13 |
| 3 | 0 | 2.63433E-06 | -5.70372E-08 | 3.17559E-10 | -2.4669E-12 |
| 8 | 0 | -6.73244E-07 | 5.48987E-09 | -1.15789E-10 | 2.43864E-13 |
| 18 | 0 | 6.56717E-05 | -1.90965E-07 | -5.11771E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.62 | mm | 0.0625 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.14 | mm | 0.0526 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.65 deg, position 1 | 11.2 | mm | 0.224 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 29.46 | mm | 0.118 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.03 | mm | 0.0681 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.22 deg, position 2 | 13.25 | mm | 0.265 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 42.97 | mm | 0.172 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.07 | mm | 0.0803 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.63 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 9.65473), `ih_2` (calculated 12.8548): the printed height
  is that without distortion.
