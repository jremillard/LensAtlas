# Zoom lens, 16 elements, 11.33 to 23.28 mm, f/4.12

- lens: US12411324B2/example-3
- source: US12411324B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 23.28
- f_number: 4.12
- half_field_deg: 59.58 to 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements and 4 aspheric surfaces. The focal length is 11.33 to 23.28 mm at f/4.12,
with a half field of 59.58 to 42.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d27 |
|---|---|---|---|---|---|
| 1 | 11.33 | 4.12 | 59.58 | 22.38 | 5.54 |
| 2 | 16.19 | 4.12 | 52.36 | 10.46 | 14.61 |
| 3 | 23.28 | 4.12 | 42.9 | 2 | 27.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.4 | 3.5 | 1.58313 / 59.4 | element 1 |
| 2 | 16.622 | 10.11 | air | asphere |
| 3 | 40.381 | 2.3 | 2.001 / 29.1 | element 2 |
| 4 | 17.403 | 8.13 | air |  |
| 5 | 90.7 | 2.3 | 1.58313 / 59.4 | element 3, asphere |
| 6 | 27.05 | 6.71 | air | asphere |
| 7 | -33.6 | 1.2 | 1.497 / 81.5 | element 4 |
| 8 | 35.822 | 0.2 | air |  |
| 9 | 30.64 | 5.08 | 1.78096 / 31.2 | element 5 |
| 10 | -75.913 | d10 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 24.524 | 1 | 1.92286 / 18.9 | element 6 |
| 13 | 12.51 | 4.95 | 1.82301 / 44 | element 7 |
| 14 | 180.357 | 2.32 | air |  |
| 15 | -59.078 | 1 | 1.8707 / 40.7 | element 8 |
| 16 | 13.098 | 5.42 | 1.8081 / 22.8 | element 9 |
| 17 | -68.419 | 3.22 | air |  |
| 18 | 19.012 | 1.2 | 2.001 / 29.1 | element 10 |
| 19 | 16.008 | 6.1 | 1.497 / 81.5 | element 11 |
| 20 | -25.44 | 0.2 | air |  |
| 21 | -36.496 | 1.1 | 1.90043 / 37.4 | element 12 |
| 22 | 103.58 | 0.2 | air |  |
| 23 | 18.461 | 1.5 | 2.0509 / 26.9 | element 13 |
| 24 | 11.671 | 10.18 | 1.497 / 81.5 | element 14 |
| 25 | -29.723 | 0.91 | air |  |
| 26 | -24.961 | 1.5 | 1.854 / 40.4 | element 15 |
| 27 | -72.116 | d27 | air | asphere |
| 28 | -264.561 | 4.01 | 1.48749 / 70.2 | element 16 |
| 29 | -55.806 | 16.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.553262 | -4.77532E-07 | -1.10588E-08 | 1.83751E-11 | -1.16497E-13 | 0 |
| 5 | 0 | 8.88984E-06 | 7.13658E-09 | -3.04399E-11 | 0 | 0 |
| 6 | 1.23047 | 1.72971E-05 | 1.91288E-08 | 1.94281E-10 | 0 | 0 |
| 27 | 0 | 2.82781E-05 | 2.1594E-08 | -4.36051E-10 | 1.38022E-12 | -1.58613E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.34 | mm | 0.0654 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.58 deg, position 1 | 19.3 | mm | 0.386 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.19 | mm | 0.0648 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.34 | mm | 0.0654 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 52.36 deg, position 2 | 21 | mm | 0.42 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.28 | mm | 0.0931 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.34 | mm | 0.0654 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.9 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 17.5527), `ih_2` (calculated 20.3955): the printed height
  is that without distortion.
