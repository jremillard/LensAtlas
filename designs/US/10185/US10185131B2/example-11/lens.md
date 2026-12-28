# Zoom lens, 9 elements, 12 to 45.6 mm, f/3.63 to 6.5

- lens: US10185131B2/example-11
- source: US10185131B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 45.6
- f_number: 3.63 to 6.5
- half_field_deg: 47.51 to 13.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 12 to 45.6
mm at f/3.63 to 6.5, with a half field of 47.51 to 13.47 degrees. The table gives 3 positions.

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
| 1 | 12 | 3.63 | 47.51 | 23.62 | 10.37 | 1.37 |
| 2 | 23.34 | 5 | 25.305 | 8.88 | 10.64 | 8.17 |
| 3 | 45.6 | 6.5 | 13.47 | 2 | 9.81 | 23.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.8 | 0.5 | 1.94595 / 17.98 | element 1 |
| 2 | 15.484 | 6.59 | air |  |
| 3 | -70.372 | 0.5 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 21.155 | 0.67 | air | asphere |
| 5 | 19.609 | 4.41 | 1.94595 / 17.98 | element 3 |
| 6 | 421.341 | d6 | air |  |
| 7 | 8.308 | 4 | 1.497 / 81.61 | element 4, asphere |
| 8 | 35.848 | 0.5 | air | asphere |
| 9 | 25.929 | 2.12 | 1.497 / 81.61 | element 5 |
| 10 | -33.929 | 0.5 | 2.00069 / 25.46 | element 6 |
| 11 | -83.621 | 1 | air |  |
| 12 | infinity | 1.32 | air | stop |
| 13 | 258.544 | 3.92 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -5.22 | 0.5 | 1.8061 / 40.92 | element 8 |
| 15 | -23.925 | d15 | air |  |
| 16 | -8.2 | 0.5 | 1.497 / 81.61 | element 9 |
| 17 | -24.601 | d17 | air | asphere |
| 18 | infinity | 2.6 | 1.51633 / 64.14 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.08236E-06 | 2.03954E-07 | -1.46805E-10 | 0 |
| 4 | 0 | 5.21886E-06 | 2.45894E-07 | 0 | 0 |
| 7 | 0 | -3.82772E-05 | 1.95822E-08 | 0 | 0 |
| 8 | 0 | 1.05719E-04 | 1.08481E-06 | 0 | 0 |
| 13 | 0 | 5.43769E-06 | 4.60911E-06 | -2.76062E-07 | 1.31726E-08 |
| 17 | 0 | 5.8255E-06 | 2.39336E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.51 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 23.34 | mm | 0.0934 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 45.6 | mm | 0.182 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
