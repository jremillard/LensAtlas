# Zoom lens, 16 elements, 20.6 to 82.03 mm, f/4.11 to 4.64

- lens: US12574644B2/example-2
- source: US12574644B2
- example: Example 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 82.03
- f_number: 4.11 to 4.64
- half_field_deg: 44.38 to 14.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 8 aspheric surfaces. The focal length is 20.6 to 82.03 mm at f/4.11 to 4.64, with a
half field of 44.38 to 14.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d14 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.6 | 4.11 | 44.38 | 0.8 | 21.08 | 7.82 | 3.35 | 5.06 | 14.78 |
| 2 | 52.77 | 4.09 | 22.29 | 19.39 | 5.04 | 2.32 | 2.9 | 9.05 | 36.69 |
| 3 | 82.03 | 4.64 | 14.76 | 37.39 | 2.14 | 1.29 | 2.14 | 11.35 | 48.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.753 | 1 | 1.94595 / 18 | element 1 |
| 2 | 62.759 | 6.65 | 1.59282 / 68.6 | element 2 |
| 3 | 1483.422 | d3 | air |  |
| 4 | 160.799 | 1.3 | 1.7725 / 49.6 | element 3 |
| 5 | 15.595 | 8.57 | air |  |
| 6 | -67.319 | 1 | 1.76802 / 49.2 | element 4, asphere |
| 7 | -1456.978 | 0.2 | air | asphere |
| 8 | 60.664 | 4.64 | 1.85478 / 24.8 | element 5 |
| 9 | -75.036 | 1.68 | air |  |
| 10 | -27.225 | 1.08 | 1.59282 / 68.6 | element 6 |
| 11 | -225.584 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 27.735 | 4.93 | 1.6935 / 53.2 | element 7, asphere |
| 14 | 127.51 | d14 | air | asphere |
| 15 | 22.391 | 1.45 | 1.95375 / 32.3 | element 8 |
| 16 | 14.34 | 6.14 | 1.497 / 81.6 | element 9 |
| 17 | 437.447 | 1.6 | air |  |
| 18 | -62.617 | 2.66 | 1.60342 / 38 | element 10 |
| 19 | -25.231 | 1.43 | 1.85451 / 25.2 | element 11 |
| 20 | -61.683 | 0.2 | air |  |
| 21 | 39.92 | 6.05 | 1.497 / 81.5 | element 12, asphere |
| 22 | -21.398 | d22 | air | asphere |
| 23 | -46.856 | 1.94 | 1.94595 / 18 | element 13 |
| 24 | -32.539 | 1.25 | air |  |
| 25 | -63.238 | 1.01 | 1.76802 / 49.2 | element 14, asphere |
| 26 | 32.617 | d26 | air | asphere |
| 27 | 92.591 | 4.3 | 1.59349 / 67 | element 15 |
| 28 | 298.382 | 3.25 | air |  |
| 29 | -42.343 | 1.26 | 1.8042 / 46.5 | element 16 |
| 30 | -72.656 | d30 | air |  |
| 31 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.947E-05 | -2.54974E-07 | 9.97597E-10 | -1.52613E-12 | -1.00409E-14 |
| 7 | 0 | 1.60463E-05 | -2.92352E-07 | 1.28472E-09 | -3.70786E-12 | -1.13059E-14 |
| 13 | 0 | 2.72063E-07 | 3.02548E-08 | -7.67144E-12 | 1.34192E-12 | 0 |
| 14 | 0 | 8.36246E-06 | 5.82577E-08 | -1.55421E-10 | 2.77914E-12 | 0 |
| 21 | 0 | -2.05555E-05 | 8.55074E-09 | -1.41679E-10 | -1.50708E-13 | 3.86515E-15 |
| 22 | 0 | 2.77066E-05 | -6.96926E-08 | -1.3067E-11 | -1.19341E-13 | 7.37877E-16 |
| 25 | 0 | 1.48305E-06 | -7.7305E-08 | 9.84206E-11 | 0 | 0 |
| 26 | 0 | 4.33661E-06 | -2.22586E-08 | 2.09339E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.38 deg, position 1 | 20.16 | mm | 0.403 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 52.77 | mm | 0.211 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.29 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 82.03 | mm | 0.328 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.76 deg, position 3 | 21.62 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful values** `ih_1` (calculated 17.8645), `ih_2` (calculated 22.3392), `ih_3` (calculated
  22.6279): the printed height is that without distortion.
