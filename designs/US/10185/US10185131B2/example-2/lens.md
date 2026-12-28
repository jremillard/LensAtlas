# Zoom lens, 8 elements, 9.08 to 18.16 mm, f/3.6 to 5.8

- lens: US10185131B2/example-2
- source: US10185131B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.08 to 18.16
- f_number: 3.6 to 5.8
- half_field_deg: 56.07 to 31.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 9.08 to
18.16 mm at f/3.6 to 5.8, with a half field of 56.07 to 31.59 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 9.08 | 3.6 | 56.07 | 9.97 | 4.61 | 1.34 |
| 2 | 13.15 | 4.8 | 41.2 | 4.07 | 4.42 | 4.77 |
| 3 | 18.16 | 5.8 | 31.585 | 0.7 | 3.74 | 9.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.241 | 0.8 | 1.80139 / 45.45 | element 1 |
| 2 | 10.305 | 4.67 | air | asphere |
| 3 | 54.715 | 0.8 | 1.72916 / 54.68 | element 2 |
| 4 | 12.746 | 4.73 | air |  |
| 5 | 14.608 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | 21.299 | d6 | air |  |
| 7 | 11.088 | 2.96 | 1.7432 / 49.34 | element 4, asphere |
| 8 | -24.868 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | -55.769 | 0.8 | 1.90366 / 31.32 | element 5 |
| 11 | 8.696 | 3.26 | 1.497 / 81.61 | element 6 |
| 12 | -8.898 | d12 | air |  |
| 13 | -21.306 | 2.3 | 1.63493 / 23.9 | element 7 |
| 14 | -18.159 | 3.05 | air |  |
| 15 | -6.991 | 1 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -16.979 | d16 | air | asphere |
| 17 | infinity | 3 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -3.94816E-06 | -3.59209E-08 |
| 7 | 0 | -1.48954E-04 | -1.15798E-06 |
| 8 | 0.225 | 1.19934E-04 | -7.57507E-07 |
| 15 | 0 | 7.84266E-05 | 1.28333E-06 |
| 16 | 0 | 1.40842E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.08 | mm | 0.0363 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 56.07 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.15 | mm | 0.0526 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.16 | mm | 0.0726 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
