# Zoom lens, 18 elements, 10 to 25 mm, f/2.67 to 2.7

- lens: US9904044B2/embodiment-11
- source: US9904044B2
- example: Numerical Embodiment 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 25
- f_number: 2.67 to 2.7
- half_field_deg: 55.95 to 30.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 3 aspheric surfaces. The focal length is 10 to 25 mm at
f/2.67 to 2.7, with a half field of 55.95 to 30.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d15 | d17 | d23 | d25 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.67 | 55.95 | 40.75 | 0.47 | 0.28 | 15.77 | 0.38 | 40.002155 |
| 2 | 15 | 2.68 | 44.61 | 20.66 | 10.45 | 10.39 | 13.7 | 2.46 | 40.004628 |
| 3 | 25 | 2.7 | 30.63 | 5.78 | 9.01 | 26.71 | 7.09 | 9.06 | 40.003784 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.946 | 2.8 | 1.696797 / 55.53 | element 1, asphere |
| 2 | 28.157 | 13.53 | air |  |
| 3 | 40.584 | 1.89 | 1.882997 / 40.76 | element 2 |
| 4 | 23.608 | 15.83 | air |  |
| 5 | -78.101 | 1.89 | 1.834 / 37.16 | element 3 |
| 6 | 44.678 | 8.13 | air |  |
| 7 | 79.057 | 4.47 | 1.620041 / 36.26 | element 4 |
| 8 | -248.175 | 0.98 | air |  |
| 9 | 91.566 | 6.1 | 1.548141 / 45.79 | element 5 |
| 10 | -61.074 | 0.94 | air |  |
| 11 | 352.619 | 1.68 | 2.001 / 29.13 | element 6 |
| 12 | 67.819 | d12 | air |  |
| 13 | 47.93 | 1.5 | 2.00069 / 25.46 | element 7 |
| 14 | 30.99 | 6.64 | 1.531717 / 48.84 | element 8 |
| 15 | -89.014 | d15 | air |  |
| 16 | 52.411 | 6.3 | 1.43875 / 94.93 | element 9, asphere |
| 17 | -52.471 | d17 | air | asphere |
| 18 | infinity | 2.09 | air | stop |
| 19 | -54.033 | 1 | 1.754998 / 52.32 | element 10 |
| 20 | 16.76 | 4.73 | 1.784696 / 26.29 | element 11 |
| 21 | -80.459 | 0.9 | air |  |
| 22 | -34.77 | 1 | 1.740999 / 52.64 | element 12 |
| 23 | 75.109 | d23 | air |  |
| 24 | -182.656 | 2.9 | 1.496999 / 81.54 | element 13 |
| 25 | -32.694 | d25 | air |  |
| 26 | 31.755 | 4.61 | 1.43875 / 94.93 | element 14 |
| 27 | -66.019 | 0.47 | air |  |
| 28 | 37.171 | 3 | 1.43875 / 94.93 | element 15 |
| 29 | 389.443 | 1 | 1.799516 / 42.22 | element 16 |
| 30 | 23.611 | 3 | air |  |
| 31 | 28.993 | 7.27 | 1.43875 / 94.93 | element 17 |
| 32 | -22.987 | 0.8 | 1.92286 / 18.9 | element 18 |
| 33 | -40.782 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.25376 | 2.28704E-06 | -6.70875E-10 | 9.77567E-13 | -9.03399E-16 | 4.23368E-19 |
| 16 | -0.803251 | -9.36601E-07 | 8.10468E-09 | -7.98653E-11 | 3.52905E-13 | -5.55071E-16 |
| 17 | 0.488557 | 8.32579E-07 | 3.66737E-09 | -4.26926E-11 | 2.26611E-13 | -4.00394E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.01 | mm | 0.16 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.95 deg, position 1 | 14.8 | mm | 0.296 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.01 | mm | 0.16 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 44.61 deg, position 2 | 14.8 | mm | 0.296 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 25 | mm | 0.1 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.01 | mm | 0.16 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 30.63 deg, position 3 | 14.8 | mm | 0.296 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 14.0852), `ih_2` (calculated 15.1215), `ih_3` (calculated
  15.4198): the printed height is that without distortion.
