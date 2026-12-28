# Zoom lens, 11 elements, 3.26 to 12.19 mm, f/1.87 to 3.79

- lens: US10247928B2/example-2
- source: US10247928B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 3.26 to 12.19
- f_number: 1.87 to 3.79
- half_field_deg: 46.34 to 13.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus including
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 3.26 to 12.19 mm at
f/1.87 to 3.79, with a half field of 46.34 to 13.71 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 3.26 | 1.87 | 46.34 | 27.79 | 2.2 | 2.2 |
| 2 | 7.82 | 2.81 | 21.215 | 9.29 | 5.78 | 6.12 |
| 3 | 18.91 | 4.27 | 8.86 | 2.4 | 9.02 | 20.77 |
| 4 | 5.05 | 2.24 | 31.94 | 16.65 | 3.58 | 3.92 |
| 5 | 12.19 | 3.79 | 13.715 | 5.08 | 7.3 | 11.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.237 | 1 | 1.90366 / 31.32 | element 1 |
| 2 | 9.656 | 2.18 | air |  |
| 3 | 20.483 | 1.2 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 8.242 | 5.61 | air | asphere |
| 5 | -11.774 | 0.8 | 1.58313 / 59.38 | element 3 |
| 6 | -27.643 | 0.1 | air |  |
| 7 | 50.637 | 1.86 | 1.94595 / 17.98 | element 4 |
| 8 | -61.381 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 9.52 | 4.14 | 1.7432 / 49.34 | element 5, asphere |
| 11 | -34.38 | 0.15 | air | asphere |
| 12 | 9.383 | 2.64 | 1.59282 / 68.63 | element 6 |
| 13 | -76.181 | 0.01 | 1.56384 / 60.67 | element 7 |
| 14 | -76.181 | 0.5 | 1.85478 / 24.8 | element 8 |
| 15 | 5.652 | 1.48 | air |  |
| 16 | -85.942 | 0.94 | 1.83481 / 42.71 | element 9 |
| 17 | -18.65 | d17 | air |  |
| 18 | -22.438 | 0.5 | 1.84666 / 23.78 | element 10 |
| 19 | 569.643 | d19 | air |  |
| 20 | 11.154 | 2.53 | 1.8061 / 40.92 | element 11, asphere |
| 21 | -25.792 | 1 | air | asphere |
| 22 | infinity | 1.32 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.84 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.69289E-05 | 2.67169E-06 | -3.76448E-08 | 2.78016E-10 |
| 4 | 0 | -1.39228E-04 | 3.17797E-06 | -5.57783E-08 | 0 |
| 10 | 0 | -1.21431E-04 | -8.17976E-07 | -8.6699E-09 | -1.56315E-10 |
| 11 | 0 | 1.03028E-04 | -1.22739E-06 | 0 | 0 |
| 20 | 0 | 2.25035E-04 | -9.59716E-06 | 1.01254E-07 | 0 |
| 21 | 0 | 7.88355E-04 | -2.98951E-05 | 4.42555E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.26 | mm | 0.013 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.34 deg, position 1 | 3.084 | mm | 0.0617 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 7.82 | mm | 0.0313 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.91 | mm | 0.0756 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 5.05 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 12.19 | mm | 0.0488 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
