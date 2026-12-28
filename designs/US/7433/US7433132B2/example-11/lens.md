# Zoom lens, 9 elements, 6.62 to 44.97 mm, f/3.44 to 5.01

- lens: US7433132B2/example-11
- source: US7433132B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 44.97
- f_number: 3.44 to 5.01
- half_field_deg: 34.28 to 4.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.62 to
44.97 mm at f/3.44 to 5.01, with a half field of 34.28 to 4.94 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.44 | 34.28 | 0.3 | 12.24 | 4 | 4.84 |
| 2 | 16.87 | 4.91 | 13.45 | 5.71 | 7.9 | 12.49 | 3.6 |
| 3 | 44.97 | 5.01 | 4.94 | 11.67 | 1.77 | 13.1 | 2.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.869 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 13.695 | 3.68 | 1.59201 / 67.07 | element 2 |
| 3 | -57.815 | d3 | air | asphere |
| 4 | -42.294 | 0.7 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 12.696 | 2.08 | air | asphere |
| 6 | -11.746 | 0.6 | 1.883 / 40.76 | element 4 |
| 7 | 9.844 | 2.01 | 1.94595 / 17.98 | element 5 |
| 8 | -13988.729 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 5.454 | 2.39 | 1.497 / 81.54 | element 6, asphere |
| 11 | -16.944 | 0.1 | air | asphere |
| 12 | 6.94 | 2.07 | 1.762 / 40.1 | element 7 |
| 13 | -6100.501 | 0.41 | 1.74 / 28.3 | element 8 |
| 14 | 3.605 | d14 | air |  |
| 15 | 17.114 | 2.64 | 1.5311 / 55.91 | element 9, asphere |
| 16 | -19.673 | d16 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -20.755 | 1.51899E-05 | -2.74484E-08 | 3.19103E-11 | 1.51082E-13 |
| 4 | -88.808 | 2.72233E-04 | -1.0327E-05 | 4.99104E-07 | -7.03571E-09 |
| 5 | 5.715 | 9.76937E-07 | -1.52989E-05 | 5.01342E-07 | -1.25456E-08 |
| 10 | -3.567 | 2.13009E-03 | -6.35403E-05 | 2.94077E-06 | -2.18484E-08 |
| 11 | 10.628 | 8.076E-04 | 6.73556E-06 | 1.75247E-06 | 7.93089E-09 |
| 15 | 0.124 | 1.29001E-04 | 1.04784E-05 | -4.85185E-07 | 7.93527E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 16.87 | mm | 0.0675 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 44.97 | mm | 0.18 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
