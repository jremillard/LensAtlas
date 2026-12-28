# Zoom lens, 12 elements, 24.71 to 67.99 mm, f/4.12

- lens: US10802249B2/embodiment-4
- source: US10802249B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.71 to 67.99
- f_number: 4.12
- half_field_deg: 41.2 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 12 elements and 5 aspheric surfaces. The focal length is 24.71 to 67.99 mm
at f/4.12, with a half field of 41.2 to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d13 | d15 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.71 | 4.12 | 41.2 | 0.7 | 22.25 | 2.21 | 3.49 | 2.79 | 8.94 | 13.5 |
| 2 | 39.93 | 4.12 | 28.45 | 11.37 | 10.04 | 3.31 | 2.39 | 2.63 | 9.11 | 24.36 |
| 3 | 67.99 | 4.12 | 17.65 | 24.73 | 2 | 4.7 | 0.99 | 1.19 | 10.54 | 42.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.263 | 4.64 | 1.72916 / 54.7 | element 1 |
| 2 | 266.824 | d2 | air |  |
| 3 | 67.746 | 1.2 | 1.90043 / 37.4 | element 2 |
| 4 | 15.564 | 9.86 | air |  |
| 5 | -100.786 | 0.9 | 1.497 / 81.5 | element 3 |
| 6 | 32.647 | 0.2 | air |  |
| 7 | 27.975 | 3.07 | 2.00069 / 25.5 | element 4 |
| 8 | 75.823 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 15.41 | 6.38 | 1.59201 / 67 | element 5, asphere |
| 11 | -41.457 | 0.97 | air | asphere |
| 12 | 865.224 | 0.8 | 1.6779 / 55.3 | element 6 |
| 13 | 14.638 | d13 | air |  |
| 14 | 22.989 | 4.35 | 1.4971 / 81.6 | element 7 |
| 15 | -30.671 | d15 | air | asphere |
| 16 | -69.681 | 4.43 | 1.59522 / 67.7 | element 8 |
| 17 | -12.298 | 0.8 | 1.85478 / 24.8 | element 9 |
| 18 | -19.189 | d18 | air |  |
| 19 | 52.703 | 0.7 | 2.001 / 29.1 | element 10 |
| 20 | 19.139 | d20 | air |  |
| 21 | -16.412 | 1.4 | 1.4971 / 81.6 | element 11, asphere |
| 22 | -134.38 | 0.15 | air | asphere |
| 23 | -1034.372 | 5.34 | 2.00069 / 25.5 | element 12 |
| 24 | -35.027 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.7705E-05 | -5.02997E-08 | -1.31982E-10 | 1.06691E-12 |
| 11 | 0 | 3.89789E-05 | -1.60822E-07 | 9.59375E-10 | -1.43458E-12 |
| 15 | 0 | 2.59262E-05 | 1.67826E-07 | -2.21218E-09 | 1.30691E-11 |
| 21 | 0 | -1.92701E-06 | -3.02604E-08 | 1.45772E-09 | -1.35008E-11 |
| 22 | 0 | -1.40335E-05 | 7.31668E-08 | -4.67991E-10 | 5.37322E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.71 | mm | 0.0988 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.5 | mm | 0.054 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.2 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 39.93 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.36 | mm | 0.0974 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.45 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 67.99 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.6 | mm | 0.17 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.65 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful values** `ih_1` (calculated 20.9638), `ih_2` (calculated 22.1728): the printed height
  is that without distortion.
