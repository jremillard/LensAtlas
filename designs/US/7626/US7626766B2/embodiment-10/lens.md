# Zoom lens, 11 elements, 5.29 to 50.82 mm, f/2.88 to 4.17

- lens: US7626766B2/embodiment-10
- source: US7626766B2
- example: Embodiment 10, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.29 to 50.82
- f_number: 2.88 to 4.17
- half_field_deg: 32.94 to 3.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, lens barrel, imaging device
and camera". It has 11 elements and 3 aspheric surfaces. The focal length is 5.29 to 50.82 mm at
f/2.88 to 4.17, with a half field of 32.94 to 3.64 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.29 | 2.88 | 32.94 | 0.7 | 16.2702 | 4.8584 | 5.3124 | 0.871174 |
| 2 | 17.24 | 3.92 | 10.54 | 9.8346 | 6.0545 | 7.5841 | 12.8018 | 0.834129 |
| 3 | 50.82 | 4.17 | 3.64 | 17.3397 | 0.9 | 18.8861 | 6.6549 | 0.898665 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.114 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 21.591 | 3.7 | 1.48749 / 70.45 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 24.457 | 2.7 | 1.7725 / 49.65 | element 3 |
| 5 | 109.77 | d5 | air |  |
| 6 | 109.77 | 0.63 | 1.83481 / 42.72 | element 4 |
| 7 | 6.258 | 4.0645 | air |  |
| 8 | infinity | 4.4 | 1.7725 / 49.65 |  |
| 9 | infinity | 4.4 | 1.7725 / 49.65 |  |
| 10 | infinity | 0.3275 | air |  |
| 11 | -20.562 | 0.72 | 1.60602 / 57.44 | element 5, asphere |
| 12 | 13.123 | 0.3126 | air |  |
| 13 | 22.973 | 1.5 | 1.84666 / 23.78 | element 6 |
| 14 | -39.342 | d14 | air |  |
| 15 | infinity | 0.9 | air | stop |
| 16 | 8.045 | 1.94 | 1.8061 / 40.73 | element 7 |
| 17 | 117.856 | 1.8917 | air |  |
| 18 | 10.924 | 2 | 1.66547 / 55.18 | element 8, asphere |
| 19 | -9.488 | 0.58 | 1.80518 / 25.46 | element 9 |
| 20 | 6.05 | d20 | air |  |
| 21 | 11.207 | 1.6 | 1.51835 / 70.33 | element 10, asphere |
| 22 | 36.946 | d22 | air |  |
| 23 | 10.854 | 2 | 1.48749 / 70.45 | element 11 |
| 24 | -37.672 | 2.265 | air |  |
| 25 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 3.4789E-04 | 2.2706E-07 | -2.5419E-08 | 5.558E-09 |
| 18 | 0 | -4.6981E-04 | 9.0647E-07 | -1.4773E-06 | 7.5355E-08 |
| 21 | 0.12112 | -6.6715E-05 | 1.6658E-06 | -1.3639E-07 | 3.2548E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.29 | mm | 0.0212 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 17.24 | mm | 0.069 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 50.82 | mm | 0.203 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
