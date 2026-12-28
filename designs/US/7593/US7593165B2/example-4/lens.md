# Zoom lens, 12 elements, 5.045 to 58.728 mm, f/3.32 to 5

- lens: US7593165B2/example-4
- source: US7593165B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.045 to 58.728
- f_number: 3.32 to 5
- half_field_deg: 38.68 to 3.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image sensing apparatus". It
has 12 elements and 4 aspheric surfaces. The focal length is 5.045 to 58.728 mm at f/3.32 to 5, with
a half field of 38.68 to 3.74 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.045 | 3.319 | 38.679 | 0.5 | 22.5268 | 2 | 2.9553 | 1.200269 |
| 2 | 17.458 | 4.418 | 12.349 | 12.9192 | 9.262 | 4.0756 | 6.1853 | 1.200811 |
| 3 | 58.728 | 5 | 3.743 | 22.5453 | 0.8366 | 5.8458 | 6.9681 | 1.202986 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.581 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 24.866 | 4.8 | 1.48749 / 70.45 | element 2 |
| 3 | 372.943 | 0.1 | air |  |
| 4 | 25.063 | 3.4 | 1.8042 / 46.49 | element 3 |
| 5 | 86.853 | d5 | air |  |
| 6 | 73.579 | 0.9 | 1.7725 / 49.65 | element 4 |
| 7 | 8.015 | 4 | air |  |
| 8 | -30.295 | 0.7 | 1.6968 / 55.48 | element 5 |
| 9 | 10.019 | 1.4 | air |  |
| 10 | 12.047 | 1.9 | 1.92286 / 20.88 | element 6 |
| 11 | 26.718 | d11 | air |  |
| 12 | 31.858 | 1.4 | 1.8042 / 46.49 | element 7 |
| 13 | -25.745 | 0.25 | air |  |
| 14 | infinity | 0.87 | air | stop |
| 15 | 9.234 | 2.4 | 1.58913 / 61.24 | element 8 |
| 16 | -8.979 | 2.5 | 1.8061 / 40.73 | element 9 |
| 17 | 5.524 | 3.7 | 1.56883 / 56.04 | element 10 |
| 18 | -10.018 | d18 | air |  |
| 19 | 14.947 | 0.8 | 1.607 / 27.1 | element 11, asphere |
| 20 | 4.428 | d20 | air | asphere |
| 21 | 23.664 | 3.6 | 1.53048 / 55.72 | element 12, asphere |
| 22 | -10.717 | 2.464 | air | asphere |
| 23 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -3.1598E-03 | 2.1518E-04 | -9.6653E-06 | 4.5571E-07 |
| 20 | 0 | -3.5151E-03 | 2.1234E-04 | -1.3183E-05 | 5.0721E-07 |
| 21 | 0 | 1.1121E-03 | 2.1813E-05 | -7.5652E-07 | 1.8315E-08 |
| 22 | 0 | 1.0148E-03 | 2.0422E-05 | -2.0878E-07 | 1.953E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.045 | mm | 0.0202 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2001 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.679 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 17.458 | mm | 0.0698 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1999 | mm | 0.00873 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 58.728 | mm | 0.235 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2003 | mm | 0.0294 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
