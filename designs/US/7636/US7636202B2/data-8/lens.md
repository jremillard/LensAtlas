# Zoom lens, 6 elements, 4.9 to 14.16 mm, f/3.5 to 5.8

- lens: US7636202B2/data-8
- source: US7636202B2
- example: Numerical Data 8, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.9 to 14.16
- f_number: 3.5 to 5.8
- half_field_deg: 41.39 to 15.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 6 elements and 5 aspheric surfaces. The focal length is 4.9 to
14.16 mm at f/3.5 to 5.8, with a half field of 41.39 to 15.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.9 | 3.5 | 41.39 | 11.52 | 2.37 | 4.36 |
| 2 | 9.97 | 4.78 | 21.285 | 3.38 | 3.31 | 7.65 |
| 3 | 14.16 | 5.8 | 15.16 | 0.95 | 3.63 | 10.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.01 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 4.112 | 1.31 | air | asphere |
| 3 | 6.467 | 2.4 | 1.8081 / 22.76 | element 2 |
| 4 | 14.808 | d4 | air |  |
| 5 | infinity | -0.45 | air | stop |
| 6 | 3.564 | 1.3 | 1.7432 / 49.34 | element 3, asphere |
| 7 | -1031719.443 | 0.5 | 1.69895 / 30.13 | element 4 |
| 8 | 3.002 | 1.3 | 1.51633 / 64.14 | element 5 |
| 9 | 7.168 | d9 | air | asphere |
| 10 | 15.178 | 1 | 1.52511 / 56.23 | element 6, asphere |
| 11 | -93.662 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.499 | 5.91222E-05 | -8.72039E-07 | 9.67999E-09 | -2.20434E-08 |
| 6 | -0.6 | 1.74918E-03 | 6.12367E-05 | 1.39082E-05 | -7.25135E-08 |
| 9 | 0 | 8.6255E-03 | 6.77041E-04 | 1.92629E-04 | 1.93182E-05 |
| 10 | 0 | -6.01806E-06 | 2.0664E-04 | 1.45236E-05 | 2.75747E-06 |
| 11 | 0 | 1.8877E-09 | 1.61596E-04 | 4.63746E-06 | 4.35434E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.9 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.39 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 9.97 | mm | 0.0399 | printed | TABLE-US-00022 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.285 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 14.16 | mm | 0.0566 | printed | TABLE-US-00022 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.16 deg, position 3 | 3.8 | mm | 0.076 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
