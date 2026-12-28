# Zoom lens, 8 elements, 14.28 to 41.22 mm, f/3.64 to 5.77

- lens: US7969661B2/example-3
- source: US7969661B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.22
- f_number: 3.64 to 5.77
- half_field_deg: 41.6 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Wide angle zoom lens and image pickup device
using the same". It has 8 elements and 3 aspheric surfaces. The focal length is 14.28 to 41.22 mm at
f/3.64 to 5.77, with a half field of 41.6 to 14.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|
| 1 | 14.28 | 3.64 | 41.6 | 29.769 | 9.781 |
| 2 | 24.25 | 4.49 | 25.2 | 12.196 | 20.766 |
| 3 | 41.22 | 5.77 | 14.9 | 1.834 | 39.603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 270.688 | 1.951 | 1.7725 / 49.6 | element 1 |
| 2 | 11.214 | 4.795 | air | asphere |
| 3 | 18.737 | 3.672 | 1.84666 / 23.78 | element 2 |
| 4 | 31.007 | d4 | air |  |
| 5 | 21.11 | 2.618 | 1.83481 / 42.71 | element 3 |
| 6 | infinity | 3.246 | air |  |
| 7 | infinity | 0.9 | air | stop |
| 8 | 17.073 | 3.84 | 1.497 / 81.54 | element 4 |
| 9 | -19.664 | 0.907 | 1.90366 / 31.32 | element 5 |
| 10 | 17.527 | 4.416 | air |  |
| 11 | 120.767 | 2.1 | 1.6968 / 55.53 | element 6 |
| 12 | -29.574 | 2.145 | air |  |
| 13 | 101.163 | 2.059 | 1.62004 / 36.26 | element 7 |
| 14 | -79.934 | d14 | air |  |
| 15 | -23.233 | 2.2 | 1.58313 / 59.38 | element 8, asphere |
| 16 | -22.235 | 11.3 | air | asphere |
| 17 | infinity | 4.082 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4735 | -8.1098E-06 | -7.8008E-08 | 3.0281E-10 | -3.2616E-12 |
| 15 | -0.5651 | 3.9089E-05 | 6.4383E-07 | -1.9877E-09 | 0 |
| 16 | 0.0398 | 6.9134E-05 | 5.3315E-07 | -6.7037E-10 | -1.1823E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 16.13 | mm | 0.0645 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6 deg, position 1 | 11.45 | mm | 0.229 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 16.13 | mm | 0.0645 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 41.22 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 16.13 | mm | 0.0645 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 16.202), `bf_2` (calculated 16.2104): printed BF 16.13 is
  the fixed sum of the image-side spaces; paraxial focus of the rounded table differs by under 0.1
  mm (lens file matches).
