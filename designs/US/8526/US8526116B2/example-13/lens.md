# Zoom lens, 13 elements, 5.05 to 48.53 mm, f/3.91 to 6.97

- lens: US8526116B2/example-13
- source: US8526116B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 48.53
- f_number: 3.91 to 6.97
- half_field_deg: 38.77 to 4.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 13 elements and 10 aspheric surfaces. The focal length is
5.05 to 48.53 mm at f/3.91 to 6.97, with a half field of 38.77 to 4.54 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 3.91 | 38.77 | 0.37 | 13.63 | 10.75 | 3.83 | 1.54 |
| 2 | 14 | 6.47 | 15.475 | 6.23 | 7.76 | 5.15 | 5.69 | 5.29 |
| 3 | 48.53 | 6.97 | 4.54 | 13.48 | 0.51 | 0.48 | 9.49 | 6.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -137.977 | 0.5 | 1.91082 / 35.25 | element 1 |
| 2 | 18.296 | 1.47 | air |  |
| 3 | infinity | 13 | 2.001 / 29.14 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 27.83 | 2.42 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -21.781 | 0.2 | air | asphere |
| 7 | 17.646 | 1.6 | 1.55332 / 71.68 | element 3, asphere |
| 8 | 5385.641 | d8 | air | asphere |
| 9 | -81.876 | 0.41 | 1.85135 / 40.1 | element 4, asphere |
| 10 | 8.178 | 1.62 | air | asphere |
| 11 | -8.966 | 0.43 | 1.59282 / 68.63 | element 5 |
| 12 | 60.035 | 0.2 | air |  |
| 13 | 22.584 | 1.56 | 1.92286 / 20.88 | element 6 |
| 14 | -38.516 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.5 | 2.97 | 1.58313 / 59.38 | element 7, asphere |
| 17 | -35.016 | 0.2 | air | asphere |
| 18 | 9.201 | 2.44 | 1.59551 / 39.24 | element 8 |
| 19 | -6.978 | 0.4 | 1.91082 / 35.25 | element 9 |
| 20 | 4.312 | 1.86 | 1.497 / 81.54 | element 10 |
| 21 | -14.893 | d21 | air |  |
| 22 | 21.967 | 1.45 | 1.69895 / 30.13 | element 11 |
| 23 | -5.828 | 0.43 | 1.883 / 40.76 | element 12 |
| 24 | 5.997 | d24 | air |  |
| 25 | 23.736 | 2.41 | 1.4971 / 81.56 | element 13, asphere |
| 26 | -9.274 | 2.37 | air | asphere |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air |  |
| 29 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -7.58837E-05 | 5.45123E-07 |
| 6 | 0 | -1.45073E-04 | 1.10767E-06 |
| 7 | 0 | 1.0682E-04 | 2.03182E-07 |
| 8 | 0 | 2.21363E-04 | -1.17891E-06 |
| 9 | 0 | -2.96088E-07 | -3.87783E-06 |
| 10 | 0 | 3.13895E-05 | -2.04445E-06 |
| 16 | 0 | -1.04239E-04 | 1.5984E-09 |
| 17 | 0 | 1.44491E-04 | -1.3916E-06 |
| 25 | 0 | 2.62391E-04 | 6.7703E-06 |
| 26 | 0 | 3.63658E-04 | 6.11788E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.77 deg, position 1 | 3.53 | mm | 0.0706 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 48.53 | mm | 0.194 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
