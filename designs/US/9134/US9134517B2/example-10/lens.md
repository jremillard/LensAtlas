# Zoom lens, 13 elements, 14.3 to 97.86 mm, f/3.7 to 6.43

- lens: US9134517B2/example-10
- source: US9134517B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.3 to 97.86
- f_number: 3.7 to 6.43
- half_field_deg: 42.04 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 5 aspheric surfaces. The focal length is 14.3 to 97.86 mm at f/3.7 to
6.43, with a half field of 42.04 to 6.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 14.3 | 3.7 | 42.04 | 0.5 | 13.67 | 1.98 | 2.62 |
| 2 | 37.4 | 5.6 | 16.165 | 11.95 | 5.63 | 5.08 | 12.22 |
| 3 | 97.86 | 6.43 | 6.25 | 28.5 | 0.5 | 7.23 | 14.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 1.1 | 2.00069 / 25.46 | element 1 |
| 2 | 36.809 | 3.45 | 1.72916 / 54.68 | element 2 |
| 3 | 144.561 | 0.15 | air |  |
| 4 | 35.266 | 3.4 | 1.59522 / 67.74 | element 3 |
| 5 | 141.357 | d5 | air |  |
| 6 | 78.673 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 10.727 | 3.41 | air |  |
| 8 | -41.048 | 0.7 | 1.883 / 40.8 | element 5 |
| 9 | 60.729 | 0.82 | air |  |
| 10 | 22.369 | 1.76 | 1.94595 / 17.98 | element 6 |
| 11 | -148.96 | 1.32 | air |  |
| 12 | -16.433 | 0.7 | 1.883 / 40.8 | element 7 |
| 13 | -66.701 | d13 | air |  |
| 14 | 11.148 | 2.83 | 1.59201 / 67.02 | element 8, asphere |
| 15 | -25.795 | 1.8 | air | asphere |
| 16 | infinity | 1.2 | air | stop |
| 17 | 22.976 | 0.7 | 1.90366 / 31.32 | element 9 |
| 18 | 7.32 | 2.87 | 1.52249 / 59.84 | element 10 |
| 19 | -16.185 | d19 | air |  |
| 20 | 88.719 | 0.9 | 1.52542 / 55.78 | element 11 |
| 21 | 13.985 | 1.2 | air | asphere |
| 22 | -34.42 | 1 | 1.52542 / 55.78 | element 12, asphere |
| 23 | 30.026 | d23 | air | asphere |
| 24 | -44.861 | 3.39 | 1.58267 / 46.42 | element 13 |
| 25 | -16.531 | 12.64 | air |  |
| 26 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | -0.369 | -5.25719E-05 | 4.91052E-07 |
| 15 | 0 | 1.39451E-04 | 0 |
| 21 | 0 | -1.57512E-05 | 2.21582E-06 |
| 22 | 0 | 4.71344E-05 | -1.58201E-06 |
| 23 | 0 | 1.44685E-04 | -4.1016E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3 | mm | 0.0572 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.04 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 37.4 | mm | 0.15 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.165 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 97.86 | mm | 0.391 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.25 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
