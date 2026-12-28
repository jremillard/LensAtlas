# Zoom lens, 22 elements, 4.85 to 173.44 mm, f/1.58 to 3.93

- lens: US10656399B2/example-3
- source: US10656399B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 173.44
- f_number: 1.58 to 3.93
- half_field_deg: 33.05 to 1.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 22 elements and 3 aspheric surfaces. The focal length is
4.85 to 173.44 mm at f/1.58 to 3.93, with a half field of 33.05 to 1.01 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d19 | d27 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.58 | 33.045 | 0.6 | 48.36 | 20.69 | 6.63 |
| 2 | 28.43 | 2.75 | 6.155 | 33.33 | 15.62 | 10.83 | 16.48 |
| 3 | 173.44 | 3.93 | 1.015 | 47.72 | 1.23 | 23.74 | 3.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 277.846 | 1.46 | 1.7859 / 44.2 | element 1 |
| 2 | 82.632 | 9.25 | 1.43875 / 94.93 | element 2 |
| 3 | -347.885 | 0.2 | air |  |
| 4 | 131.947 | 1 | 1.741 / 52.64 | element 3 |
| 5 | 62.076 | 9.63 | 1.43875 / 94.93 | element 4 |
| 6 | -875.388 | 0.1 | air |  |
| 7 | 59.692 | 6.93 | 1.43875 / 94.93 | element 5 |
| 8 | 1028.236 | 0.1 | air |  |
| 9 | 43.728 | 5.57 | 1.43875 / 94.93 | element 6 |
| 10 | 154.196 | d10 | air |  |
| 11 | 916.021 | 1.1 | 1.75501 / 51.16 | element 7, asphere |
| 12 | 8.116 | 4.43 | air |  |
| 13 | -17.561 | 0.52 | 1.72916 / 54.68 | element 8 |
| 14 | 29.316 | 0.2 | air |  |
| 15 | 19.601 | 2.4 | 1.85478 / 24.8 | element 9 |
| 16 | -68.006 | 0.88 | air |  |
| 17 | -21.262 | 0.5 | 1.43875 / 94.93 | element 10 |
| 18 | -80 | 1.2 | 1.834 / 37.16 | element 11 |
| 19 | -53.703 | d19 | air |  |
| 20 | infinity | 1.1 | air | stop |
| 21 | 25.879 | 5 | 1.497 / 81.54 | element 12, asphere |
| 22 | -52.192 | 0.2 | air | asphere |
| 23 | 116.915 | 0.7 | 1.7725 / 49.6 | element 13 |
| 24 | 55.851 | 4.3 | 1.43875 / 94.93 | element 14 |
| 25 | -23.726 | 0.2 | air |  |
| 26 | -237.208 | 0.6 | 1.72916 / 54.68 | element 15 |
| 27 | 29.828 | d27 | air |  |
| 28 | 30.623 | 3.5 | 1.43875 / 94.93 | element 16 |
| 29 | -27.129 | 0.1 | air |  |
| 30 | 20.645 | 3.15 | 1.43875 / 94.93 | element 17 |
| 31 | -37.135 | 0.6 | 1.8044 / 39.59 | element 18 |
| 32 | 120 | d32 | air |  |
| 33 | 26.106 | 0.7 | 1.816 / 46.62 | element 19 |
| 34 | 7.055 | 3.39 | 1.53172 / 48.84 | element 20 |
| 35 | -88.316 | 0.8 | air |  |
| 36 | 13.78 | 0.8 | 1.72916 / 54.68 | element 21 |
| 37 | 7.2 | 2.5 | 1.43875 / 94.93 | element 22 |
| 38 | 38.667 | 3.5 | air |  |
| 39 | infinity | 2.12 | 1.51633 / 64.14 |  |
| 40 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 3.47269E-05 | -2.00109E-07 | 3.97844E-10 |
| 21 | 0 | -1.53766E-05 | 9.66591E-09 | 0 |
| 22 | 0 | 3.31032E-05 | 3.04919E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.045 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 173.44 | mm | 0.694 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
