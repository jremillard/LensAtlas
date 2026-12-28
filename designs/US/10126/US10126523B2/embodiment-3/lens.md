# Zoom lens, 12 elements, 4.1 to 19.35 mm, f/3.62 to 5.75

- lens: US10126523B2/embodiment-3
- source: US10126523B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 19.35
- f_number: 3.62 to 5.75
- half_field_deg: 33.36 to 8.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 7 aspheric surfaces. The focal length is 4.1 to 19.35 mm at f/3.62
to 5.75, with a half field of 33.36 to 8.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 3.62 | 33.36 | 0.3 | 3.74 | 5.19 | 3.06 | 2.68 |
| 2 | 9.27 | 4.8 | 17.94 | 2.99 | 1.58 | 2.48 | 2.73 | 5.18 |
| 3 | 19.35 | 5.75 | 8.81 | 5.67 | 0.3 | 0.09 | 1.23 | 7.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.075 | 0.3 | 2.00272 / 19.3 | element 1 |
| 2 | 6.637 | 1 | air |  |
| 3 | infinity | 5 | 2.10205 / 16.8 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 8.027 | 1.52 | 1.804 / 46.6 | element 2, asphere |
| 6 | -17.264 | d6 | air | asphere |
| 7 | -6.787 | 0.3 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 5.218 | 0.35 | air | asphere |
| 9 | -21.265 | 0.3 | 1.83481 / 42.7 | element 4 |
| 10 | 5.268 | 0.9 | 1.92286 / 18.9 | element 5 |
| 11 | -23.349 | d11 | air |  |
| 12 | 6.845 | 1.1 | 1.4971 / 81.6 | element 6, stop, asphere |
| 13 | -5.08 | 0.3 | 1.91082 / 35.3 | element 7 |
| 14 | -11.554 | d14 | air |  |
| 15 | 15.525 | 2 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -9.064 | 0.1 | air |  |
| 17 | 16.444 | 2.3 | 1.53775 / 74.7 | element 9 |
| 18 | -6.913 | 0.3 | 2.00069 / 25.5 | element 10 |
| 19 | -10.927 | d19 | air |  |
| 20 | 58.443 | 1.2 | 1.69895 / 30.1 | element 11 |
| 21 | -7.437 | 0.3 | 1.9027 / 31 | element 12 |
| 22 | 9.142 | d22 | air | asphere |
| 23 | infinity | 0.25 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.88037E-04 | -1.73403E-07 | -1.05807E-07 |
| 6 | 0 | 9.29714E-05 | 0 | 0 |
| 7 | 0 | 2.44483E-03 | 0 | 0 |
| 8 | 0 | -1.0985E-03 | 2.74774E-04 | -2.71004E-05 |
| 12 | 0 | -1.00335E-03 | 4.77786E-05 | 0 |
| 15 | 0 | -6.49254E-04 | 5.34648E-06 | -1.70166E-07 |
| 22 | 0 | 8.18814E-04 | 4.71103E-05 | -4.48221E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.34 | mm | 0.0134 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.27 | mm | 0.0371 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.84 | mm | 0.0234 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 19.35 | mm | 0.0774 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.34 | mm | 0.0334 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
- The table has no stop row; the stop is placed from the printed entrance pupil position. The
  printed half angle of view equals atan(image height / f), so it does not include distortion.
