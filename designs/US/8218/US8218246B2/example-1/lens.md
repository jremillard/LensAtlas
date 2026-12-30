# Zoom lens, 17 elements, 4.1 mm, f/1.66

- lens: US8218246B2/example-1
- source: US8218246B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 1.66
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 5 aspheric surfaces. The focal length is 4.1 mm at f/1.66.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 318.471 | 3.2 | 1.84666 / 23.9 | element 1 |
| 2 | 79.665 | 1.88 | air |  |
| 3 | 105.168 | 7.87 | 1.59319 / 67.9 | element 2 |
| 4 | -443.202 | 0.2 | air |  |
| 5 | 60.442 | 8.61 | 1.497 / 81.5 | element 3 |
| 6 | 457.728 | 0.2 | air |  |
| 7 | 52.824 | 4.55 | 1.83481 / 42.7 | element 4 |
| 8 | 112.737 | 0.77 | air |  |
| 9 | 65.502 | 1.15 | 2.00069 / 25.5 | element 5 |
| 10 | 10.807 | 3.9 | air |  |
| 11 | 105.788 | 1 | 1.864 / 40.6 | element 6 |
| 12 | 31.349 | 2.41 | air | asphere |
| 13 | -26.972 | 0.85 | 1.7725 / 49.6 | element 7 |
| 14 | 35.658 | 1.19 | air |  |
| 15 | 31.147 | 3.1 | 1.94595 / 18 | element 8 |
| 16 | -55.157 | 48.62 | air |  |
| 17 | infinity | 2.73 | air | stop |
| 18 | 94.677 | 0.8 | 1.883 / 40.8 | element 9 |
| 19 | 15.502 | 4.2 | 1.84666 / 23.9 | element 10 |
| 20 | -25.424 | 0.14 | air |  |
| 21 | -22.315 | 0.8 | 2.0033 / 28.3 | element 11 |
| 22 | 65.817 | 4.75 | air |  |
| 23 | 47.103 | 3.6 | 1.58313 / 59.4 | element 12, asphere |
| 24 | -26.35 | 0.2 | air | asphere |
| 25 | -204.574 | 2 | 1.48749 / 70.2 | element 13 |
| 26 | -34.181 | 0.8 | 1.80518 / 25.4 | element 14 |
| 27 | -236.092 | 12.77 | air |  |
| 28 | 30.446 | 3.6 | 1.58313 / 59.4 | element 15, asphere |
| 29 | -47.912 | 0.2 | air | asphere |
| 30 | 89.803 | 0.9 | 1.92286 / 18.9 | element 16 |
| 31 | 29.082 | 3.5 | 1.51633 / 64.1 | element 17 |
| 32 | -37.022 | 5.81 | air |  |
| 33 | infinity | 0.8 | 1.5242 / 60 |  |
| 34 | infinity | 2.43 | 1.544 / 70 |  |
| 35 | infinity | 1.5 | air |  |
| 36 | infinity | 20 | 1.58913 / 61.1 |  |
| 37 | infinity | 0.5 | 1.49831 / 65.1 |  |
| 38 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | -15.0514 | 0 | 6.00285E-05 | 0 | -1.50604E-07 | 0 | -1.01899E-09 | 0 |
| 23 | 6.02208 | 1.77478E-05 | 0 | -2.17672E-06 | 0 | -5.57323E-09 | 0 | 2.05066E-10 |
| 24 | -4.79881 | 5.67317E-06 | 0 | -3.80459E-06 | 0 | 2.38819E-08 | 0 | -8.23521E-11 |
| 28 | 0.00600573 | 0 | 1.94847E-05 | 0 | -2.31853E-07 | 0 | 1.72707E-09 | 0 |
| 29 | -7.31653 | 0 | 3.06179E-05 | 0 | -2.22436E-07 | 0 | 1.98088E-09 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 12 | 2.69112E-11 | 0 | 4.79984E-14 |
| 23 | 0 | -1.17497E-12 | 0 |
| 24 | 0 | 0 | 0 |
| 28 | 2.04797E-11 | 0 | 0 |
| 29 | 2.07228E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.83 | mm | 0.0913 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 16, 27, 32 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
