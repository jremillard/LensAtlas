# Zoom lens, 14 elements, 8.1 to 15.07 mm, f/4.1

- lens: US11480776B2/example-2
- source: US11480776B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 15.07
- f_number: 4.1
- half_field_deg: 91.51 to 90.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus having the
same". It has 14 elements with spherical surfaces only. The focal length is 8.1 to 15.07 mm at
f/4.1, with a half field of 91.51 to 90.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 4.1 | 91.51 | 3.88 | 17.92 | 7.77 | 13.13 |
| 2 | 11.97 | 4.1 | 90 | 3.84 | 6.25 | 4.16 | 24.44 |
| 3 | 15.07 | 4.1 | 90.32 | 3.41 | 1.7 | 3.54 | 31.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.371 | 2.5 | 1.76385 / 48.5 | element 1 |
| 2 | 14.745 | 14.38 | air |  |
| 3 | 263.184 | 1.35 | 1.53775 / 74.7 | element 2 |
| 4 | 20.476 | 5.83 | air |  |
| 5 | -39.045 | 1.2 | 1.59282 / 68.6 | element 3 |
| 6 | 33.526 | 0.24 | air |  |
| 7 | 26.797 | 6.12 | 1.85025 / 30.1 | element 4 |
| 8 | -37.028 | d8 | air |  |
| 9 | -25.901 | 1.3 | 1.91082 / 35.3 | element 5 |
| 10 | -122.028 | d10 | air |  |
| 11 | infinity | 1 | air |  |
| 12 | 24.286 | 2.5 | 1.48749 / 70.2 | element 6 |
| 13 | -95.78 | 0.2 | air |  |
| 14 | 20.038 | 1 | 1.95375 / 32.3 | element 7 |
| 15 | 11.039 | 3.62 | 1.51742 / 52.4 | element 8 |
| 16 | 231.303 | 2.5 | air |  |
| 17 | infinity | 6.09 | air | stop |
| 18 | 1764.677 | 0.9 | 1.673 / 38.3 | element 9 |
| 19 | 15.325 | 3.96 | 1.76385 / 48.5 | element 10 |
| 20 | -112.119 | d20 | air |  |
| 21 | 53.37 | 3.77 | 1.437 / 95.1 | element 11 |
| 22 | -76.916 | 0.3 | air |  |
| 23 | -276.683 | 6.34 | 1.437 / 95.1 | element 12 |
| 24 | -16.095 | 1.2 | 1.883 / 40.8 | element 13 |
| 25 | -21.73 | 0.94 | air |  |
| 26 | -17.489 | 1.4 | 1.883 / 40.8 | element 14 |
| 27 | -24.438 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.13 | mm | 0.0525 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.97 | mm | 0.0479 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.44 | mm | 0.0978 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 15.07 | mm | 0.0603 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.63 | mm | 0.127 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 11.5 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 17 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 21.5 mm at position 3: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
