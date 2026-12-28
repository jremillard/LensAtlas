# Zoom lens, 16 elements, 24.72 to 62.74 mm, f/4.42 to 4.46

- lens: US12574644B2/example-3
- source: US12574644B2
- example: Example 3, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 62.74
- f_number: 4.42 to 4.46
- half_field_deg: 39.38 to 19.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 8 aspheric surfaces. The focal length is 24.72 to 62.74 mm at f/4.42 to 4.46, with a
half field of 39.38 to 19.02 degrees. The table gives 3 positions.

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
| 1 | 24.72 | 4.42 | 39.38 | 1.49 | 11.38 | 8.45 | 2.88 | 7.08 | 20.67 |
| 2 | 38.44 | 4.01 | 29.355 | 17.28 | 5.61 | 5.37 | 3 | 9 | 29.03 |
| 3 | 62.74 | 4.46 | 19.02 | 35.13 | 1.92 | 3.28 | 2.68 | 8.9 | 46.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.644 | 1.26 | 1.92286 / 20.9 | element 1 |
| 2 | 84.093 | 6.26 | 1.59282 / 68.6 | element 2 |
| 3 | -38481.902 | d3 | air |  |
| 4 | 53.441 | 1.3 | 1.7725 / 49.6 | element 3 |
| 5 | 14.888 | 8.96 | air |  |
| 6 | -78.144 | 1.54 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 115.746 | 0.2 | air | asphere |
| 8 | 38.92 | 5.24 | 1.85478 / 24.8 | element 5 |
| 9 | -173.218 | 2.68 | air |  |
| 10 | -30.433 | 1.39 | 1.59282 / 68.6 | element 6 |
| 11 | 571.595 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 30.686 | 2.41 | 1.6935 / 53.2 | element 7, asphere |
| 14 | 58.89 | d14 | air | asphere |
| 15 | 20.501 | 0.9 | 1.95375 / 32.3 | element 8 |
| 16 | 15.719 | 5.87 | 1.497 / 81.6 | element 9 |
| 17 | -645.614 | 2.38 | air |  |
| 18 | -82.826 | 2.97 | 1.60342 / 38 | element 10 |
| 19 | -24.735 | 1 | 1.85451 / 25.2 | element 11 |
| 20 | -64.612 | 0.2 | air |  |
| 21 | 34.133 | 6.2 | 1.497 / 81.5 | element 12, asphere |
| 22 | -22.071 | d22 | air | asphere |
| 23 | -37.014 | 1.8 | 1.94595 / 18 | element 13 |
| 24 | -29.31 | 1.1 | air |  |
| 25 | -53.211 | 1 | 1.76802 / 49.2 | element 14, asphere |
| 26 | 45.672 | d26 | air | asphere |
| 27 | 73.114 | 1.78 | 1.59349 / 67 | element 15 |
| 28 | 175.162 | 5.14 | air |  |
| 29 | -20.549 | 1 | 1.8042 / 46.5 | element 16 |
| 30 | -29.53 | d30 | air |  |
| 31 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.02235E-06 | -1.26698E-07 | 3.27566E-10 | -6.57437E-13 | 3.59543E-15 |
| 7 | 0 | -1.03112E-05 | -1.74132E-07 | 9.54366E-10 | -6.45069E-12 | 2.82181E-14 |
| 13 | 0 | 4.18805E-06 | 5.78188E-08 | -4.30261E-10 | 3.52438E-12 | 0 |
| 14 | 0 | 1.45249E-05 | 1.01004E-07 | -7.06082E-10 | 4.89981E-12 | 0 |
| 21 | 0 | -2.15711E-05 | 3.3796E-08 | 1.30507E-10 | -2.86132E-12 | 1.50502E-14 |
| 22 | 0 | 3.13199E-05 | 3.43701E-08 | -1.37924E-10 | -1.52635E-12 | 1.1924E-14 |
| 25 | 0 | 1.4217E-05 | -4.48626E-08 | -4.31178E-10 | 0 | 0 |
| 26 | 0 | 1.3266E-05 | -3.94819E-08 | -2.41699E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.38 deg, position 1 | 20.29 | mm | 0.406 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 38.44 | mm | 0.154 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.355 deg, position 2 | 21.62 | mm | 0.432 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 62.74 | mm | 0.251 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 19.02 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful values** `ih_1` (calculated 18.4228), `ih_3` (calculated 22.2917): the printed height
  is that without distortion.
