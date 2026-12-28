# Zoom lens, 9 elements, 14.29 to 41.19 mm, f/3.63 to 5.76

- lens: US7969661B2/example-1
- source: US7969661B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.29 to 41.19
- f_number: 3.63 to 5.76
- half_field_deg: 41.6 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Wide angle zoom lens and image pickup device
using the same". It has 9 elements and 4 aspheric surfaces. The focal length is 14.29 to 41.19 mm at
f/3.63 to 5.76, with a half field of 41.6 to 14.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 14.29 | 3.63 | 41.6 | 30.536 | 12.365 |
| 2 | 24.24 | 4.48 | 25.1 | 12.468 | 24.006 |
| 3 | 41.19 | 5.76 | 14.9 | 1.81 | 43.987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 622.057 | 1.95 | 1.7725 / 49.6 | element 1 |
| 2 | 16.257 | 1.163 | air |  |
| 3 | 24.068 | 2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 13.129 | 5.26 | air | asphere |
| 5 | 20.929 | 3.122 | 1.84666 / 23.78 | element 3 |
| 6 | 35.453 | d6 | air |  |
| 7 | 21.231 | 2.719 | 1.83481 / 42.71 | element 4 |
| 8 | infinity | 3.245 | air |  |
| 9 | infinity | 0.9 | air | stop |
| 10 | 19.264 | 3.39 | 1.497 / 81.54 | element 5 |
| 11 | -19.264 | 1.615 | 1.90366 / 31.32 | element 6 |
| 12 | 19.264 | 3.564 | air |  |
| 13 | -357.683 | 2.113 | 1.70154 / 41.24 | element 7 |
| 14 | -29.309 | 1.672 | air |  |
| 15 | 88.348 | 2.652 | 1.51823 / 58.9 | element 8 |
| 16 | -41.868 | d16 | air |  |
| 17 | -25.613 | 2.2 | 1.52542 / 55.78 | element 9, asphere |
| 18 | -23.984 | 11.3 | air | asphere |
| 19 | infinity | 4.082 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.0761 | 9.4881E-05 | -1.0061E-06 | 5.5441E-09 | -1.5976E-11 |
| 4 | 0 | 6.6885E-05 | -1.3641E-06 | 7.5439E-09 | -3.0175E-11 |
| 17 | -3.3181 | 5.1432E-05 | -6.3896E-08 | -1.7711E-10 | 0 |
| 18 | -1.92 | 8.7907E-05 | -8.3092E-08 | -1.11376E-10 | 2.4384E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.29 | mm | 0.0572 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 16.13 | mm | 0.0645 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6 deg, position 1 | 11.45 | mm | 0.229 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 16.13 | mm | 0.0645 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.19 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 16.13 | mm | 0.0645 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 16.2055): printed BF 16.13 is the fixed sum of the
  image-side spaces; paraxial focus of the rounded table differs by under 0.1 mm (lens file
  matches).
