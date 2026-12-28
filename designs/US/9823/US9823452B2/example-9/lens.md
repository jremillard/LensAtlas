# Zoom lens, 10 elements, 14.27 to 41.08 mm, f/3.6 to 5.8

- lens: US9823452B2/example-9
- source: US9823452B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.27 to 41.08
- f_number: 3.6 to 5.8
- half_field_deg: 40.84 to 15.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 8 aspheric surfaces. The focal length is 14.27 to 41.08 mm at f/3.6 to
5.8, with a half field of 40.84 to 15.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 14.27 | 3.6 | 40.845 | 7 | 10.16 | 10.84 | 1 |
| 2 | 23.84 | 4.5 | 25.705 | 7.82 | 4.04 | 8.26 | 11.61 |
| 3 | 41.08 | 5.8 | 15.23 | 4.93 | 1 | 5.73 | 28.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.1 | 1.8 | 1.83481 / 42.71 | element 1 |
| 2 | 12.405 | 4.96 | air |  |
| 3 | 59.606 | 1.5 | 1.59201 / 67.02 | element 2, asphere |
| 4 | 25.757 | 1.3 | air | asphere |
| 5 | 19.535 | 2.3 | 1.92286 / 20.88 | element 3 |
| 6 | 34.35 | d6 | air |  |
| 7 | -17.018 | 1.2 | 1.7725 / 49.6 | element 4 |
| 8 | -40.147 | d8 | air |  |
| 9 | 12.875 | 2.8 | 1.72903 / 54.04 | element 5, asphere |
| 10 | -36.095 | 1.3 | air | asphere |
| 11 | infinity | 2.65 | air | stop |
| 12 | 269.966 | 1 | 1.90366 / 31.32 | element 6 |
| 13 | 8.754 | 3.48 | 1.497 / 81.54 | element 7 |
| 14 | -18.725 | d14 | air |  |
| 15 | -413.167 | 2.28 | 1.84666 / 23.78 | element 8 |
| 16 | -28.161 | 1.15 | air |  |
| 17 | -22.828 | 1.02 | 1.53071 / 55.69 | element 9, asphere |
| 18 | -104.075 | 2.7 | air | asphere |
| 19 | -16.557 | 1.5 | 1.55332 / 71.68 | element 10, asphere |
| 20 | -63.534 | d20 | air | asphere |
| 21 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.87273E-06 | -7.35826E-09 | 1.36027E-09 | 0 |
| 4 | 0 | -2.28093E-05 | 0 | 0 | 0 |
| 9 | 0 | -5.55585E-05 | 3.87032E-08 | 0 | 0 |
| 10 | 0.225 | 6.03921E-05 | -5.912E-09 | 0 | 0 |
| 17 | 0 | -1.57432E-05 | -5.18335E-07 | 1.40203E-08 | 0 |
| 18 | 0 | -1.91152E-05 | -1.12919E-06 | 1.74449E-08 | 0 |
| 19 | 0 | 4.72418E-06 | -8.53043E-07 | 1.66384E-08 | -1.25167E-10 |
| 20 | 0 | -5.41806E-06 | -1.16285E-07 | 9.74462E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.27 | mm | 0.0571 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.845 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 23.84 | mm | 0.0954 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 41.08 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
