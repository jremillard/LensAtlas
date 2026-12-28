# Zoom lens, 12 elements, 4.44 to 84.77 mm, f/3.62 to 7.02

- lens: US9088724B2/example-3
- source: US9088724B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.44 to 84.77
- f_number: 3.62 to 7.02
- half_field_deg: 41.16 to 2.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 5 aspheric surfaces. The focal length is 4.44 to 84.77 mm at f/3.62 to
7.02, with a half field of 41.16 to 2.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.44 | 3.62 | 41.165 | 0.3 | 18.92 | 3.1 | 2.52 | 3.28 |
| 2 | 18.81 | 6.05 | 10.7 | 8.85 | 6.64 | 5.74 | 8.36 | 3.19 |
| 3 | 84.77 | 7.02 | 2.455 | 20.35 | 0.3 | 5.24 | 12.82 | 3.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.295 | 0.7 | 1.94595 / 17.98 | element 1 |
| 2 | 15.851 | 0.1 | air |  |
| 3 | 15.851 | 3.2 | 1.497 / 81.54 | element 2 |
| 4 | -71.909 | d4 | air | asphere |
| 5 | -56.757 | 0.3 | 1.883 / 40.76 | element 3 |
| 6 | 6.602 | 2.3 | air |  |
| 7 | -40.246 | 0.4 | 1.7432 / 49.34 | element 4, asphere |
| 8 | 25.058 | 0.1 | air |  |
| 9 | 12.886 | 1.5 | 1.94595 / 17.98 | element 5 |
| 10 | -547.191 | 0.35 | air |  |
| 11 | -29.955 | 0.3 | 1.83481 / 42.71 | element 6 |
| 12 | 75.965 | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 4.867 | 1.6 | 1.58313 / 59.38 | element 7, asphere |
| 15 | -27.904 | 0.3 | air | asphere |
| 16 | 17.068 | 0.9 | 1.61881 / 63.85 | element 8 |
| 17 | 2236.619 | 0 | air |  |
| 18 | 2236.619 | 0.3 | 1.91082 / 35.25 | element 9 |
| 19 | 4.074 | 0.2 | air |  |
| 20 | 4.719 | 1.49 | 1.58313 / 59.38 | element 10 |
| 21 | -13.32 | d21 | air |  |
| 22 | -2972.62 | 0.4 | 1.7432 / 49.34 | element 11 |
| 23 | 5.59 | d23 | air |  |
| 24 | 60 | 2.2 | 1.7432 / 49.34 | element 12 |
| 25 | -9.5 | d25 | air | asphere |
| 26 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.4 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.87035E-05 | -2.10391E-08 | 5.48618E-13 | 0 |
| 7 | 0 | 1.81191E-04 | -1.66031E-06 | 1.65462E-07 | 0 |
| 14 | 0 | -4.11881E-04 | 6.21513E-07 | 1.02195E-07 | -3.3827E-08 |
| 15 | 0 | 8.41667E-04 | -1.83259E-21 | 0 | 0 |
| 25 | 0 | 4.96859E-04 | -7.38374E-06 | 8.49509E-08 | -7.26513E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.44 | mm | 0.0178 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.165 deg, position 1 | 3.39 | mm | 0.0678 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 18.81 | mm | 0.0752 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 84.77 | mm | 0.339 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
