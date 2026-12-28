# Zoom lens, 10 elements, 14.28 to 41.24 mm, f/3.83 to 6.29

- lens: US10185131B2/example-5
- source: US10185131B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.24
- f_number: 3.83 to 6.29
- half_field_deg: 41.67 to 15.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 10 elements and 4 aspheric surfaces. The focal length is 14.28 to
41.24 mm at f/3.83 to 6.29, with a half field of 41.67 to 15.04 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.83 | 41.675 | 16.17 | 4.34 | 1.99 |
| 2 | 24.27 | 4.99 | 25.005 | 6.58 | 4.19 | 8.3 |
| 3 | 41.24 | 6.29 | 15.035 | 0.7 | 4.37 | 18.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.385 | 0.9 | 1.83481 / 42.71 | element 1 |
| 2 | 12.341 | 5.74 | air |  |
| 3 | -25.77 | 0.8 | 1.816 / 46.62 | element 2 |
| 4 | -51.77 | 0.3 | air |  |
| 5 | 23.925 | 1.68 | 1.92286 / 18.9 | element 3 |
| 6 | 40 | d6 | air |  |
| 7 | 12.836 | 3.06 | 1.6935 / 53.21 | element 4, asphere |
| 8 | -50.586 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 14.521 | 1.71 | 1.56732 / 42.82 | element 5 |
| 11 | -24.798 | 1.26 | 1.84666 / 23.78 | element 6 |
| 12 | 15.438 | 2.36 | air |  |
| 13 | 41.575 | 1 | 1.883 / 40.76 | element 7 |
| 14 | 8.78 | 2.32 | 1.57501 / 41.5 | element 8 |
| 15 | -14.868 | d15 | air |  |
| 16 | -25.316 | 1.23 | 1.63493 / 23.9 | element 9, asphere |
| 17 | -15.397 | 2 | air |  |
| 18 | -8.948 | 1 | 1.53071 / 55.69 | element 10 |
| 19 | 3523.421 | d19 | air | asphere |
| 20 | infinity | 4 | 1.51633 / 64.14 |  |
| 21 | infinity | 2.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1.197 | 3.41103E-05 | 1.74365E-07 |
| 8 | 0 | 4.42108E-05 | 0 |
| 16 | 0 | -1.1016E-04 | -7.45198E-07 |
| 19 | 0 | -1.84016E-04 | 1.79808E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.675 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.27 | mm | 0.0971 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 41.24 | mm | 0.165 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
