# Zoom lens, 8 elements, 14.28 to 41.16 mm, f/3.6 to 5.8

- lens: US9823452B2/example-2
- source: US9823452B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.16
- f_number: 3.6 to 5.8
- half_field_deg: 41.05 to 15.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 5 aspheric surfaces. The focal length is 14.28 to 41.16 mm at f/3.6 to
5.8, with a half field of 41.05 to 15.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.6 | 41.05 | 7.51 | 9.32 | 11.57 | 1.11 |
| 2 | 24.26 | 4.5 | 25.655 | 8.71 | 3.6 | 7.39 | 14.19 |
| 3 | 41.16 | 5.8 | 15.34 | 4.83 | 1 | 5.95 | 29.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.804 | 1.8 | 1.80139 / 45.45 | element 1 |
| 2 | 12.967 | 4.6 | air | asphere |
| 3 | 19 | 2.79 | 1.92286 / 20.88 | element 2 |
| 4 | 31.48 | d4 | air |  |
| 5 | -16.5 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | -40.249 | d6 | air |  |
| 7 | 13.595 | 2.8 | 1.72903 / 54.04 | element 4, asphere |
| 8 | -31.549 | 1.3 | air | asphere |
| 9 | infinity | 3 | air | stop |
| 10 | 360.334 | 1 | 1.90366 / 31.32 | element 5 |
| 11 | 9.242 | 3.49 | 1.497 / 81.54 | element 6 |
| 12 | -16.916 | d12 | air |  |
| 13 | -41.552 | 3.5 | 1.84666 / 23.78 | element 7 |
| 14 | -17.376 | 2.73 | air |  |
| 15 | -9.558 | 1.5 | 1.58313 / 59.46 | element 8, asphere |
| 16 | -40.884 | d16 | air | asphere |
| 17 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.14746E-05 | -2.22199E-07 | 7.61955E-10 | -7.50212E-12 | -5.57614E-14 |
| 7 | 0 | -4.44026E-05 | -9.99398E-08 | 0 | 0 | 0 |
| 8 | 0.225 | 7.5966E-05 | -1.99448E-07 | 0 | 0 | 0 |
| 15 | 0 | 2.11485E-04 | -1.33603E-06 | 2.02084E-09 | 4.41446E-10 | 0 |
| 16 | 0 | 9.66989E-05 | -1.84982E-06 | 5.04395E-09 | 1.19975E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.05 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.26 | mm | 0.097 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 41.16 | mm | 0.165 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
