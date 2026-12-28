# Zoom lens, 15 elements, 6.26 to 61.27 mm, f/1.44 to 3

- lens: US8878982B2/example-1
- source: US8878982B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.26 to 61.27
- f_number: 1.44 to 3
- half_field_deg: 26.77 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 15 elements and 2 aspheric surfaces. The focal length is 6.26 to 61.27 mm at
f/1.44 to 3, with a half field of 26.77 to 2.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d25 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.26 | 1.44 | 26.77 | 0.79 | 11.33 | 12.42 | 6.29 | 2.9 | 3.977979 |
| 2 | 24.42 | 2.7 | 7.07 | 15.09 | 3.01 | 6.44 | 2.87 | 6.32 | 3.982698 |
| 3 | 61.27 | 3 | 2.8 | 20.11 | 2.73 | 1.69 | 8.55 | 0.64 | 4.001107 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.93 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 22.066 | 4.38 | 1.48749 / 70.2 | element 2 |
| 3 | -327.223 | 0.17 | air |  |
| 4 | 21.463 | 2.62 | 1.60311 / 60.6 | element 3 |
| 5 | 72.302 | d5 | air |  |
| 6 | 82.209 | 0.63 | 1.883 / 40.8 | element 4 |
| 7 | 9.524 | 1.24 | air |  |
| 8 | 27.577 | 0.55 | 1.834 / 37.2 | element 5 |
| 9 | 8.082 | 2.74 | air |  |
| 10 | -14.901 | 0.55 | 1.63854 / 55.4 | element 6 |
| 11 | 413.057 | 0.17 | air |  |
| 12 | 19.743 | 2.25 | 1.92286 / 18.9 | element 7 |
| 13 | -81.702 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 11.451 | 3.95 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -62.934 | 0.59 | air | asphere |
| 17 | 37.988 | 1.98 | 1.48749 / 70.2 | element 9 |
| 18 | -70.097 | 0.2 | air |  |
| 19 | 20.607 | 0.65 | 2.00069 / 25.5 | element 10 |
| 20 | 9.143 | 0.61 | air |  |
| 21 | 11.454 | 4.11 | 1.48749 / 70.2 | element 11 |
| 22 | -18.823 | 0.95 | air |  |
| 23 | -33.365 | 1.44 | 1.83481 / 42.7 | element 12 |
| 24 | -13.232 | 0.55 | 1.62299 / 58.2 | element 13 |
| 25 | 11.743 | d25 | air |  |
| 26 | 13.6 | 3.1 | 1.7725 / 49.6 | element 14 |
| 27 | -16.617 | 0.55 | 1.84666 / 23.9 | element 15 |
| 28 | -122.927 | d28 | air |  |
| 29 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 |
|---|---|---|---|
| 15 | -0.7393 | 1.966E-06 | 3.501E-08 |
| 16 | -211.2 | 1.275E-05 | -2.919E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.26 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 26.77 deg, position 1 | 3.03 | mm | 0.0606 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.42 | mm | 0.0977 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.07 deg, position 2 | 3.03 | mm | 0.0606 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 61.27 | mm | 0.245 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 3.03 | mm | 0.0606 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
