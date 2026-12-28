# Zoom lens, 13 elements, 3.65 to 108 mm, f/2.87 to 5.76

- lens: US8184377B2/embodiment-4
- source: US8184377B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 3.65 to 108
- f_number: 2.87 to 5.76
- half_field_deg: 47.1 to 1.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 3.65 to 108 mm
at f/2.87 to 5.76, with a half field of 47.1 to 1.96 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.65 | 2.87 | 47.1 | 0.7 | 34.88 | 7.78 | 2.61 | 1.36 | 6.98 |
| 2 | 7.07 | 3.7 | 28.7 | 7.53 | 21.32 | 2.89 | 2.72 | 5.38 | 8.35 |
| 3 | 19.95 | 4.56 | 10.9 | 27.32 | 7.34 | 2.71 | 2.72 | 9.31 | 15.08 |
| 4 | 108 | 5.76 | 1.96 | 54.61 | 1.6 | 2.38 | 2.79 | 22.64 | 7.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.341 | 1.4 | 2.00069 / 25.5 | element 1 |
| 2 | 51.711 | 4.76 | 1.497 / 81.5 | element 2 |
| 3 | -533.545 | 0.15 | air |  |
| 4 | 47.021 | 3.21 | 1.7725 / 49.6 | element 3 |
| 5 | 134.387 | d5 | air |  |
| 6 | 222.276 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 9.418 | 3.74 | air |  |
| 8 | 33.065 | 1 | 1.8596 / 40.4 | element 5 |
| 9 | 9.308 | 1.94 | air | asphere |
| 10 | 24.992 | 1 | 1.48749 / 70.2 | element 6 |
| 11 | 18.144 | 0.84 | air |  |
| 12 | 16.663 | 2.28 | 1.92286 / 18.9 | element 7 |
| 13 | 75.945 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 7.809 | 2.51 | 1.55332 / 71.7 | element 8, asphere |
| 16 | 33.977 | 3.17 | air | asphere |
| 17 | 15.741 | 0.7 | 1.80518 / 25.4 | element 9 |
| 18 | 8.129 | 0.42 | air |  |
| 19 | 11.872 | 2.28 | 1.48749 / 70.2 | element 10 |
| 20 | -10.484 | d20 | air |  |
| 21 | -7.56 | 0.55 | 1.804 / 46.6 | element 11 |
| 22 | 78.309 | 1.25 | 1.48749 / 70.2 | element 12 |
| 23 | -11.119 | d23 | air |  |
| 24 | 27.138 | 1.7 | 1.48749 / 70.2 | element 13 |
| 25 | -33.257 | d25 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | -2.37707 | 1.61662E-04 | -1.57508E-06 | 0 |
| 15 | -0.351719 | -9.49961E-06 | -4.43262E-07 | 5.01439E-09 |
| 16 | -10.0023 | 1.75529E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.65 | mm | 0.0146 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.51 | mm | 0.034 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.1 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 7.07 | mm | 0.0283 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.88 | mm | 0.0395 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 19.95 | mm | 0.0798 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.6 | mm | 0.0664 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 108 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 9.33 | mm | 0.054 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
