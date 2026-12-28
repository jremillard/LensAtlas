# Zoom lens, 22 elements, 123 to 391.98 mm, f/4.08

- lens: US10955644B2/example-37
- source: US10955644B2
- example: Example 37, TABLE-US-00039 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 123 to 391.98
- f_number: 4.08
- half_field_deg: 5.04 to 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 22 elements and 2 aspheric surfaces. The
focal length is 123 to 391.98 mm at f/4.08, with a half field of 5.04 to 1.58 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 123 | 4.08 | 5.045 | 15.72 | 98.4 | 5.35 | 10.37 | 20.04 |
| 2 | 230.02 | 4.08 | 2.695 | 57.84 | 38.58 | 10.55 | 13.14 | 17.28 |
| 3 | 391.98 | 4.08 | 1.58 | 95.06 | 1.5 | 9.9 | 5.5 | 24.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.897 | 10 | 1.48749 / 70.23 | element 1 |
| 2 | -674.479 | 0.4 | air |  |
| 3 | 127.85 | 3.18 | 1.72047 / 34.71 | element 2 |
| 4 | 79.056 | 11.92 | 1.43875 / 94.66 | element 3 |
| 5 | 372.544 | d5 | air |  |
| 6 | 325.364 | 2.2 | 1.48749 / 70.23 | element 4 |
| 7 | 42.832 | 7.5 | 1.84666 / 23.78 | element 5 |
| 8 | 56.004 | 5.41 | air |  |
| 9 | -114.233 | 1.8 | 1.72916 / 54.68 | element 6 |
| 10 | 291.883 | d10 | air |  |
| 11 | 55.547 | 8 | 1.744 / 44.78 | element 7 |
| 12 | 8009.089 | 2.96 | air |  |
| 13 | 36.712 | 9.36 | 1.497 / 81.54 | element 8 |
| 14 | -145.681 | 3.39 | 1.734 / 51.47 | element 9 |
| 15 | 31.298 | 2.89 | air |  |
| 16 | 63.371 | 2 | 1.85478 / 24.8 | element 10 |
| 17 | 34.377 | 5.49 | 1.497 / 81.54 | element 11 |
| 18 | 92.475 | 3.5 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 34.323 | 8.05 | 1.497 / 81.54 | element 12, asphere |
| 21 | -81.95 | d21 | air | asphere |
| 22 | 2288.34 | 1.09 | 1.72916 / 54.68 | element 13 |
| 23 | 28.803 | 2 | 1.85478 / 24.8 | element 14 |
| 24 | 33.789 | d24 | air |  |
| 25 | 76.985 | 1.2 | 1.801 / 34.97 | element 15 |
| 26 | 29.222 | 2.9 | air |  |
| 27 | 31.416 | 4.2 | 1.51633 / 64.14 | element 16 |
| 28 | -46.497 | 3 | air |  |
| 29 | 348.043 | 2.8 | 1.85478 / 24.8 | element 17 |
| 30 | -57.901 | 1 | 1.59282 / 68.63 | element 18 |
| 31 | 44.647 | 6.5 | air |  |
| 32 | -85.929 | 1 | 1.7725 / 49.6 | element 19 |
| 33 | 33.687 | 3 | air |  |
| 34 | 40.033 | 3.7 | 1.673 / 38.15 | element 20 |
| 35 | 119.042 | 10.5 | air |  |
| 36 | 41.69 | 6 | 1.738 / 32.26 | element 21 |
| 37 | -36.127 | 1.5 | 1.8081 / 22.76 | element 22 |
| 38 | 1705.348 | 26.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -3.23418E-06 | -1.47108E-09 | -4.13399E-12 |
| 21 | 0 | 9.79393E-07 | -1.46072E-09 | -1.78826E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 123 | mm | 0.492 | printed | TABLE-US-00039 or the text next to it |
| f_2 | focal length | position 2 | 230.02 | mm | 0.92 | printed | TABLE-US-00039 or the text next to it |
| f_3 | focal length | position 3 | 391.98 | mm | 1.57 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
