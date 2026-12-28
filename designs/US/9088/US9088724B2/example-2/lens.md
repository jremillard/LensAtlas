# Zoom lens, 11 elements, 4.37 to 84.77 mm, f/3.11 to 6.69

- lens: US9088724B2/example-2
- source: US9088724B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.37 to 84.77
- f_number: 3.11 to 6.69
- half_field_deg: 41.42 to 2.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 8 aspheric surfaces. The focal length is 4.37 to 84.77 mm at f/3.11 to
6.69, with a half field of 41.42 to 2.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.37 | 3.11 | 41.425 | 0.45 | 22.12 | 2.45 | 6.79 | 3.77 |
| 2 | 18.81 | 4.36 | 10.775 | 10.27 | 7.08 | 7.19 | 7.42 | 3.15 |
| 3 | 84.77 | 6.69 | 2.57 | 18.02 | 0.54 | 10.72 | 11.66 | 1.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.596 | 0.5 | 2.0017 / 20.6 | element 1 |
| 2 | 16.496 | 0.1 | air |  |
| 3 | 14.964 | 3.1 | 1.72916 / 54.68 | element 2, asphere |
| 4 | -582.501 | d4 | air | asphere |
| 5 | -127.826 | 0.28 | 1.883 / 40.76 | element 3 |
| 6 | 6.336 | 2.4 | air |  |
| 7 | -12.366 | 0.44 | 1.7432 / 49.34 | element 4, asphere |
| 8 | 13.831 | 0.05 | air |  |
| 9 | 11.67 | 1.7 | 1.94595 / 17.98 | element 5 |
| 10 | -182.398 | d10 | air | asphere |
| 11 | infinity | 0.66 | air | stop |
| 12 | 6.065 | 1.64 | 1.58313 / 59.38 | element 6, asphere |
| 13 | -37.023 | 0.3 | air | asphere |
| 14 | 16.94 | 1 | 1.58313 / 59.38 | element 7 |
| 15 | 88.444 | 0.1 | air |  |
| 16 | 102.253 | 0.3 | 1.90366 / 34 | element 8 |
| 17 | 4.82 | 0.1 | air |  |
| 18 | 5.142 | 1.87 | 1.58313 / 59.38 | element 9 |
| 19 | -15.863 | d19 | air | asphere |
| 20 | 362039.377 | 0.5 | 1.5311 / 55.91 | element 10 |
| 21 | 5.257 | d21 | air |  |
| 22 | 141.877 | 2.5 | 1.5311 / 55.91 | element 11 |
| 23 | -6.454 | d23 | air | asphere |
| 24 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.30273E-06 | -4.71943E-08 | -8.92165E-11 | 0 |
| 4 | 0 | 6.58637E-06 | -3.13826E-08 | 1.81998E-10 | 0 |
| 7 | 0 | 1.8246E-04 | 4.29807E-06 | -2.37813E-08 | 0 |
| 10 | 0 | 6.5483E-05 | 1.88605E-06 | 0 | 0 |
| 12 | 0 | -2.32743E-04 | 1.71429E-06 | -9.76141E-08 | 1.87507E-08 |
| 13 | 0 | 3.8675E-04 | -6.1244E-07 | 1.67085E-07 | 8.65302E-09 |
| 19 | 0 | 1.59977E-04 | 7.15466E-06 | 0 | 0 |
| 23 | 0 | 1.00416E-03 | -1.31391E-06 | -3.62695E-07 | 1.41161E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.37 | mm | 0.0175 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.425 deg, position 1 | 3.39 | mm | 0.0678 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 18.81 | mm | 0.0752 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 84.77 | mm | 0.339 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
