# Zoom lens, 9 elements, 14.19 to 40.84 mm, f/3.63 to 5.77

- lens: US10185131B2/example-9
- source: US10185131B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.19 to 40.84
- f_number: 3.63 to 5.77
- half_field_deg: 41.6 to 14.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 14.19 to
40.84 mm at f/3.63 to 5.77, with a half field of 41.6 to 14.94 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 14.19 | 3.63 | 41.6 | 21.85 | 9.18 | 1.74 |
| 2 | 24.14 | 4.61 | 24.595 | 8.76 | 9.82 | 6.7 |
| 3 | 40.84 | 5.77 | 14.935 | 2 | 9.46 | 16.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.557 | 0.9 | 1.94595 / 17.98 | element 1 |
| 2 | 16.718 | 5.06 | air |  |
| 3 | -88.24 | 0.9 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 23.101 | 0.65 | air | asphere |
| 5 | 19.838 | 4.28 | 1.94595 / 17.98 | element 3 |
| 6 | 418.035 | d6 | air |  |
| 7 | 9.538 | 3.67 | 1.497 / 81.61 | element 4, asphere |
| 8 | -309.161 | 0.5 | air | asphere |
| 9 | 140.536 | 1.8 | 1.497 / 81.61 | element 5 |
| 10 | -22.276 | 0.9 | 2.00069 / 25.46 | element 6 |
| 11 | -36.252 | 1 | air |  |
| 12 | infinity | 2.88 | air | stop |
| 13 | -637.823 | 3.85 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -5.509 | 0.92 | 1.8061 / 40.92 | element 8 |
| 15 | -21.738 | d15 | air |  |
| 16 | -8.2 | 1.82 | 1.497 / 81.61 | element 9 |
| 17 | -29.073 | d17 | air | asphere |
| 18 | infinity | 2.6 | 1.51633 / 64.14 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.6551E-06 | 1.89251E-07 | -1.82841E-10 | 0 |
| 4 | 0 | 1.46909E-05 | 2.29144E-07 | 0 | 0 |
| 7 | 0 | -3.79449E-05 | -7.96296E-08 | 0 | 0 |
| 8 | 0 | 8.31258E-05 | 1.97382E-07 | 0 | 0 |
| 13 | 0 | 6.79418E-05 | 4.59739E-06 | -2.48651E-07 | 1.16932E-08 |
| 17 | 0 | -3.91665E-06 | 1.16045E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.19 | mm | 0.0568 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 24.14 | mm | 0.0966 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 40.84 | mm | 0.163 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
