# Zoom lens, 14 elements, 18.61 to 131.27 mm, f/3.6 to 5.77

- lens: US8514496B2/table-5
- source: US8514496B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.61 to 131.27
- f_number: 3.6 to 5.77
- half_field_deg: 38.44 to 6.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "High zoom-ratio zoom lens
system". It has 14 elements and 2 aspheric surfaces. The focal length is 18.61 to 131.27 mm at f/3.6
to 5.77, with a half field of 38.44 to 6.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 18.61 | 3.6 | 38.44 | 2.376 | 19.328 | 7.235 | 36.831193 |
| 2 | 70.04 | 5.19 | 11.16 | 32.17 | 6.635 | 2.596 | 60.739264 |
| 3 | 131.27 | 5.77 | 6.04 | 43.348 | 1.98 | 2.102 | 69.33159 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.353 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 59.717 | 7.769 | 1.5168 / 64.2 | element 2 |
| 3 | -508.034 | 0.15 | air |  |
| 4 | 50.408 | 5.051 | 1.7725 / 49.6 | element 3 |
| 5 | 153.947 | d5 | air |  |
| 6 | 445.617 | 0.2 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 137.322 | 1.25 | 1.83481 / 42.7 | element 5 |
| 8 | 12.602 | 5.403 | air |  |
| 9 | -37.692 | 1.22 | 1.83481 / 42.7 | element 6 |
| 10 | 49 | 0.5 | air |  |
| 11 | 29.241 | 3.678 | 1.84666 / 23.8 | element 7 |
| 12 | -29.241 | 0.726 | air |  |
| 13 | -19.166 | 1.25 | 1.7725 / 49.6 | element 8 |
| 14 | -113.209 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 57.543 | 2.279 | 1.48749 / 70.4 | element 9 |
| 17 | -57.543 | 0.5 | air |  |
| 18 | 23.413 | 3.731 | 1.48749 / 70.4 | element 10 |
| 19 | -118.753 | 0.598 | air |  |
| 20 | -38.149 | 1.3 | 1.70154 / 41.2 | element 11 |
| 21 | 293.464 | d21 | air |  |
| 22 | 21.643 | 4.31 | 1.497 / 81.6 | element 12 |
| 23 | -46.908 | 2.672 | air |  |
| 24 | -289.027 | 1.5 | 1.8045 / 39.6 | element 13 |
| 25 | 14.753 | 4.298 | 1.58913 / 61.2 | element 14 |
| 26 | -130.439 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.996E-05 | -9.705E-08 | 3.359E-10 | -3.629E-13 |
| 26 | 0 | 4.561E-05 | 1.617E-07 | 4.136E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.61 | mm | 0.0744 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.832 | mm | 0.147 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.44 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 70.04 | mm | 0.28 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.738 | mm | 0.243 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.16 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 131.27 | mm | 0.525 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.328 | mm | 0.277 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.04 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
