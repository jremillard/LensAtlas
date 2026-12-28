# Zoom lens, 12 elements, 12.37 to 98.97 mm, f/3.66 to 5.88

- lens: US9134517B2/example-13
- source: US9134517B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.37 to 98.97
- f_number: 3.66 to 5.88
- half_field_deg: 46.28 to 6.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 8 aspheric surfaces. The focal length is 12.37 to 98.97 mm at f/3.66
to 5.88, with a half field of 46.28 to 6.38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 12.37 | 3.66 | 46.28 | 0.5 | 27.9 | 2.94 | 6.77 |
| 2 | 34.89 | 5.36 | 17.72 | 13.39 | 9.41 | 7.69 | 17.04 |
| 3 | 98.97 | 5.88 | 6.375 | 37.05 | 0.5 | 11.65 | 17.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 40.408 | 5.39 | 1.497 / 81.61 | element 2 |
| 3 | 148.519 | 0.15 | air |  |
| 4 | 43.367 | 3.64 | 1.7725 / 49.6 | element 3 |
| 5 | 129.806 | d5 | air |  |
| 6 | 102.12 | 0.7 | 1.72916 / 54.68 | element 4 |
| 7 | 10.74 | 6.87 | air |  |
| 8 | -53.754 | 0.7 | 1.52542 / 55.78 | element 5, asphere |
| 9 | 30.828 | 1.06 | air |  |
| 10 | 62.171 | 3.12 | 1.63493 / 23.9 | element 6 |
| 11 | -33.76 | 1.24 | air | asphere |
| 12 | -20.508 | 0.7 | 1.52542 / 55.78 | element 7, asphere |
| 13 | -59.369 | d13 | air | asphere |
| 14 | 11.493 | 3.48 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -36.204 | 1 | air | asphere |
| 16 | infinity | 1.68 | air | stop |
| 17 | 53.701 | 0.7 | 1.883 / 40.8 | element 9 |
| 18 | 8.323 | 3.82 | 1.497 / 81.61 | element 10 |
| 19 | -17.545 | d19 | air |  |
| 20 | -100.992 | 0.7 | 1.66998 / 39.27 | element 11 |
| 21 | 15.797 | d21 | air |  |
| 22 | 333.25 | 4 | 1.52542 / 55.78 | element 12, asphere |
| 23 | -25.969 | 13.84 | air | asphere |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -3.79054E-06 | -9.01129E-08 | 0 |
| 11 | 0 | 1.12212E-05 | -3.2038E-07 | 0 |
| 12 | 0 | -4.60448E-06 | -4.83434E-07 | 0 |
| 13 | 0 | -6.22804E-05 | -2.2273E-07 | 0 |
| 14 | -0.96 | 2.48978E-05 | 3.24628E-07 | -2.5167E-09 |
| 15 | 0 | 9.222E-05 | -1.15938E-07 | -3.13306E-09 |
| 22 | 0 | -3.48589E-05 | 7.14848E-08 | 0 |
| 23 | 0 | -3.97779E-05 | 1.67389E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.37 | mm | 0.0495 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.28 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 34.89 | mm | 0.14 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.72 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 98.97 | mm | 0.396 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.375 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
