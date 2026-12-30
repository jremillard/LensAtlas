# Zoom lens, 17 elements, 16.48 to 34.01 mm, f/2.9

- lens: US7593171B2/example-3
- source: US7593171B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 34.01
- f_number: 2.9
- half_field_deg: 52.6 to 32.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 4 aspheric surfaces. The focal length is 16.48 to 34.01
mm at f/2.9, with a half field of 52.6 to 32.45 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d16 | d23 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.9 | 52.6 | 26.31 | 0.11 | 9.55 | 38.686388 |
| 2 | 24.19 | 2.9 | not given | 10.54 | 5.32 | 5.53 | 45.640599 |
| 3 | 34.01 | 2.9 | 32.45 | 1.51 | 10.67 | 0.18 | 55.552282 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 288.06 | 2.2 | 1.772499 / 49.6 | element 1, asphere |
| 2 | 21.847 | 9.23 | air | asphere |
| 3 | 179.064 | 1.6 | 1.772499 / 49.6 | element 2 |
| 4 | 35.728 | 0.16 | 1.5164 / 52.2 | element 3 |
| 5 | 45.896 | 5.55 | air | asphere |
| 6 | -87.955 | 1.6 | 1.43875 / 95 | element 4 |
| 7 | 77.176 | 0.15 | air |  |
| 8 | 41.548 | 4.2 | 1.720467 / 34.7 | element 5 |
| 9 | 302.524 | d9 | air |  |
| 10 | 53.939 | 1 | 1.805181 / 25.4 | element 6 |
| 11 | 24.342 | 5.4 | 1.54072 / 47.2 | element 7 |
| 12 | -379.7 | 0.15 | air |  |
| 13 | 98.598 | 2.55 | 1.772499 / 49.6 | element 8 |
| 14 | -203.219 | 4.58 | air |  |
| 15 | 59.105 | 3.8 | 1.622992 / 58.2 | element 9 |
| 16 | -80.72 | d16 | air |  |
| 17 | infinity | 1.9 | air | stop |
| 18 | -108.231 | 1.4 | 1.882997 / 40.8 | element 10 |
| 19 | 96.824 | 2.41 | air |  |
| 20 | -38.412 | 1.1 | 1.762001 / 40.1 | element 11 |
| 21 | 22.989 | 5.5 | 1.84666 / 23.8 | element 12 |
| 22 | -84.335 | 1.23 | air |  |
| 23 | infinity | d23 | air |  |
| 24 | 32.62 | 8.5 | 1.496999 / 81.5 | element 13 |
| 25 | -21.18 | 1.2 | 1.84666 / 23.9 | element 14 |
| 26 | -33.328 | 0.2 | air |  |
| 27 | 536.674 | 1.2 | 1.834 / 37.2 | element 15 |
| 28 | 20.978 | 6.95 | 1.496999 / 81.5 | element 16 |
| 29 | -107.98 | 0.2 | air |  |
| 30 | 209.444 | 2.9 | 1.6779 / 55.3 | element 17 |
| 31 | -122.514 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.61425E-05 | -2.56938E-08 | 3.58029E-11 | -2.96463E-14 | 1.05468E-17 |
| 2 | 0 | -4.20003E-07 | -8.13666E-09 | 2.06654E-11 | -1.5409E-14 | 0 |
| 5 | 0 | 1.81457E-05 | 1.54225E-09 | -1.21902E-10 | 2.80858E-13 | -2.5161E-16 |
| 31 | 0 | 6.92791E-06 | -3.05818E-10 | 3.43712E-11 | 3.97409E-14 | -3.78651E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 24.19 | mm | 0.0968 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 34.01 | mm | 0.136 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Position 2: the heading prints 21.2 mm with a full field of 91.1 degrees, which belong together.
  The spaces are printed for 24.19 mm, and the lens gives that focal length. So the field was left
  out for this position.
