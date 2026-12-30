# Zoom lens, 14 elements, 3.12 to 31.26 mm, f/1.85 to 3

- lens: US8891173B2/example-5
- source: US8891173B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.12 to 31.26
- f_number: 1.85 to 3
- half_field_deg: 39.24 to 5.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with the
zoom lens". It has 14 elements and 5 aspheric surfaces. The focal length is 3.12 to 31.26 mm at
f/1.85 to 3, with a half field of 39.24 to 5.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.12 | 1.85 | 39.24 | 0.76 | 32.2 | 9.79 | 1.89 | 3.13 | 2.5 | 0.428135 |
| 2 | 4.73 | 2.14 | 32.38 | 5.33 | 16.67 | 16.1 | 2.32 | 7.35 | 2.49 | 0.436237 |
| 3 | 31.26 | 3 | 5.48 | 29.25 | 1.71 | 1.21 | 13 | 2.28 | 2.82 | 0.429707 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.016 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 34.961 | 6.24 | 1.60311 / 60.6 | element 2 |
| 3 | 507.3 | 0.2 | air |  |
| 4 | 37.589 | 2.74 | 1.7859 / 44.2 | element 3 |
| 5 | 122.368 | d5 | air |  |
| 6 | -1239.3 | 0.9 | 1.804 / 46.6 | element 4 |
| 7 | 8.462 | 2.82 | air |  |
| 8 | 55.043 | 0.8 | 1.7433 / 49.3 | element 5 |
| 9 | 27.169 | 1.07 | air | asphere |
| 10 | -34.09 | 0.8 | 1.7859 / 44.2 | element 6 |
| 11 | 19.129 | 0.3 | air |  |
| 12 | 17.181 | 2 | 1.92286 / 18.9 | element 7 |
| 13 | 250.279 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 13.137 | 3.5 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -54.509 | 4.99 | air | asphere |
| 17 | 16.547 | 0.5 | 1.92286 / 18.9 | element 9 |
| 18 | 9.181 | 1.78 | air |  |
| 19 | 12.632 | 2.46 | 1.6968 / 55.5 | element 10 |
| 20 | -24.098 | d20 | air |  |
| 21 | -33.872 | 0.5 | 1.55332 / 71.7 | element 11, asphere |
| 22 | 8.608 | d22 | air | asphere |
| 23 | 18.028 | 1.32 | 1.59282 / 68.6 | element 12 |
| 24 | 140.663 | 0.3 | air |  |
| 25 | 15.817 | 0.5 | 1.92286 / 18.9 | element 13 |
| 26 | 10.106 | 2.92 | 1.713 / 53.9 | element 14 |
| 27 | -44.976 | d27 | air |  |
| 28 | infinity | 1.86 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.15 | air |  |
| 30 | infinity | 0.5 | 1.49 / 70 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | -4.11855 | -3.47729E-05 | -1.83132E-07 | -1.19784E-09 | -1.23502E-10 | -7.9177E-13 |
| 15 | -2.78522 | 1.5213E-04 | -5.03131E-07 | 2.02356E-08 | 1.38174E-10 | -8.87037E-12 |
| 16 | 3.35227 | 1.22604E-04 | 1.20989E-07 | 1.1108E-08 | -7.63185E-11 | -2.55794E-12 |
| 21 | -85.4682 | -3.90697E-05 | 1.32877E-06 | -2.37517E-07 | -2.37318E-09 | 5.18905E-10 |
| 22 | -0.995498 | 4.03442E-04 | -6.53274E-06 | -1.90482E-07 | 7.91243E-09 | 3.70686E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.12 | mm | 0.0125 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.64 | mm | 0.0226 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 4.73 | mm | 0.0189 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.63 | mm | 0.0225 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 31.26 | mm | 0.125 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.96 | mm | 0.0238 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
