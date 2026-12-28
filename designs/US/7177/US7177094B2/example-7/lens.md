# Zoom lens, 9 elements, 6.006 to 14.497 mm, f/2.82 to 4.3

- lens: US7177094B2/example-7
- source: US7177094B2
- example: Example 7, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.006 to 14.497
- f_number: 2.82 to 4.3
- half_field_deg: 32.7 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 6.006 to 14.497 mm at
f/2.82 to 4.3, with a half field of 32.7 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.00574 | 2.8248 | 32.7 | 13.57761 | 1.39965 | 7.23336 |
| 2 | 9.32712 | 3.531 | 21.5 | 7.20846 | 9.6381 | 5.38063 |
| 3 | 14.49692 | 4.2987 | 13.9 | 1.49942 | 5.8179 | 14.89331 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.2933 | 1.2 | 1.7859 / 44.2 | element 1 |
| 2 | 9.1188 | 2.9 | air | asphere |
| 3 | infinity | 12.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 580.7411 | 0.9 | 1.58267 / 46.42 | element 2 |
| 6 | 7.7517 | 0.44 | air |  |
| 7 | 8.2515 | 1.9 | 1.84666 / 23.78 | element 3 |
| 8 | 15.6144 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 5.7808 | 2.5 | 1.7432 / 49.34 | element 4, asphere |
| 11 | 13 | 0.7 | 1.84666 / 23.78 | element 5 |
| 12 | 5.2982 | 0.8 | air |  |
| 13 | 14.1056 | 1.5 | 1.72916 / 54.68 | element 6 |
| 14 | -27.2119 | d14 | air |  |
| 15 | 13.789 | 1.4 | 1.48749 / 70.23 | element 7 |
| 16 | 20.8162 | d16 | air |  |
| 17 | 100.9793 | 0.8 | 1.84666 / 23.78 | element 8 |
| 18 | 13.5 | 2.1 | 1.8061 / 40.92 | element 9 |
| 19 | -25.2224 | 0.66 | air | asphere |
| 20 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.3601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.4911E-05 | -1.165E-06 | 4.2491E-09 |
| 10 | 0 | -2.3339E-04 | -2.6427E-06 | -2.6924E-07 |
| 19 | 0 | 1.809E-04 | 4.123E-06 | -1.2807E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.00574 | mm | 0.024 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.7 deg, position 1 | 3.65 | mm | 0.073 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 9.32712 | mm | 0.0373 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.5 deg, position 2 | 3.65 | mm | 0.073 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 14.49692 | mm | 0.058 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.9 deg, position 3 | 3.65 | mm | 0.073 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
