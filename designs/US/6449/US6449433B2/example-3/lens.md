# Zoom lens, 16 elements, 7.4 to 49.5 mm, f/2.22 to 3.6

- lens: US6449433B2/example-3
- source: US6449433B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.4 to 49.5
- f_number: 2.22 to 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 16 elements and 2
aspheric surfaces. The focal length is 7.4 to 49.5 mm at f/2.22 to 3.6. The table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.4 | 2.22 | not given | 1 | 23.018 | 1 | 1.399 | 2.009215 |
| 2 | 23 | 2.64 | not given | 20.9 | 5.87 | 4.206 | 3.217 | 2.007808 |
| 3 | 49.5 | 3.6 | not given | 28.705 | 1 | 1 | 16.734 | 2.000135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.356 | 1.2 | 1.7985 / 22.6 | element 1 |
| 2 | 49.435 | 4.655 | 1.4931 / 83.58 | element 2 |
| 3 | 579.022 | 0.1 | air |  |
| 4 | 35.101 | 4.695 | 1.4931 / 83.58 | element 3 |
| 5 | 120.463 | d5 | air |  |
| 6 | 70.488 | 0.8 | 1.78831 / 47.32 | element 4 |
| 7 | 8.526 | 5.198 | air |  |
| 8 | -90.436 | 0.8 | 1.7545 / 51.57 | element 5 |
| 9 | -785.404 | 2.674 | 1.84666 / 23.82 | element 6 |
| 10 | -17.628 | 0.515 | air |  |
| 11 | -14.87 | 0.8 | 1.48749 / 70.44 | element 7 |
| 12 | 45.809 | 1.366 | air |  |
| 13 | -26.33 | 1.344 | 1.84666 / 23.82 | element 8 |
| 14 | -30.311 | d14 | air | asphere |
| 15 | infinity | 0.8 | air | stop |
| 16 | 11.633 | 2.165 | 1.8042 / 46.5 | element 9 |
| 17 | 78.024 | 4.756 | air |  |
| 18 | -96.322 | 1.561 | 1.7545 / 51.57 | element 10 |
| 19 | -14.086 | 0.8 | 1.84666 / 23.82 | element 11 |
| 20 | 20.484 | 0.155 | air | asphere |
| 21 | 10.937 | 2.506 | 1.48749 / 70.44 | element 12 |
| 22 | -29.274 | 2.186 | air |  |
| 23 | 90.101 | 1.374 | 1.7985 / 22.6 | element 13 |
| 24 | -61.263 | d24 | air |  |
| 25 | 29.977 | 0.8 | 1.85 / 40.04 | element 14 |
| 26 | 10.683 | 3.356 | air |  |
| 27 | 11.252 | 1.235 | 1.7985 / 22.6 | element 15 |
| 28 | 13.786 | d28 | air |  |
| 29 | 22.159 | 1.546 | 1.7985 / 22.6 | element 16 |
| 30 | 89.583 | 1.176 | air |  |
| 31 | infinity | 3 | 1.5168 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -5.5658E-05 | -1.8456E-07 | -6.0664E-09 |
| 20 | 0 | 2.8248E-04 | 1.7454E-06 | 3.2532E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 23 | mm | 0.092 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 49.5 | mm | 0.198 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
