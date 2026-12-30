# Zoom lens, 11 elements, 18.2 to 37.73 mm, f/3.13 to 5.76

- lens: US8547644B2/example-5
- source: US8547644B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 18.2 to 37.73
- f_number: 3.13 to 5.76
- half_field_deg: 36.89 to 17.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with
zoom lens". It has 11 elements and 4 aspheric surfaces. The focal length is 18.2 to 37.73 mm at
f/3.13 to 5.76, with a half field of 36.89 to 17.39 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.13 | 36.89 | 13.81 | 1.93 | 3.38 |
| 2 | 31.45 | 4.42 | 23.48 | 3.99 | 2.69 | 10.14 |
| 3 | 43.61 | 5.76 | 17.39 | 1.15 | 2.45 | 17.89 |
| 4 | 23.84 | 3.63 | 29.81 | 7.62 | 2.68 | 5.64 |
| 5 | 37.73 | 5.09 | 19.9 | 2.15 | 2.66 | 13.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -94.621 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 15.06 | 4.34 | air |  |
| 3 | 21.162 | 2.46 | 2.0196 / 21.5 | element 2, asphere |
| 4 | 33.575 | d4 | air |  |
| 5 | 19.374 | 3.63 | 1.59201 / 67 | element 3, asphere |
| 6 | -35.255 | 0.1 | air |  |
| 7 | 23.4 | 1.93 | 1.55332 / 71.7 | element 4 |
| 8 | -58.814 | 0.8 | 1.80518 / 25.4 | element 5 |
| 9 | 97.707 | 2.19 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -29.238 | 1.4 | 1.73077 / 40.5 | element 6, asphere |
| 12 | 14.838 | 0 | air |  |
| 13 | 14.532 | 3.03 | 1.55332 / 71.7 | element 7 |
| 14 | -11.027 | d14 | air |  |
| 15 | -62.514 | 1.5 | 1.51633 / 64.2 | element 8 |
| 16 | 299.115 | 2 | air |  |
| 17 | -28.651 | 2.36 | 1.80518 / 25.4 | element 9 |
| 18 | -14.939 | 3.46 | air | asphere |
| 19 | -8.874 | 1.2 | 1.804 / 46.6 | element 10 |
| 20 | -105.647 | d20 | air |  |
| 21 | -200 | 3.6 | 1.883 / 40.8 | element 11 |
| 22 | -28.459 | 0.1 | air |  |
| 23 | infinity | 2.36 | 1.5168 / 64.2 |  |
| 24 | infinity | 1.1 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.85163E-06 | 2.51995E-08 | -1.23319E-10 | 5.11219E-13 |
| 5 | 0 | -3.51899E-05 | -6.64966E-08 | -2.63782E-09 | 3.67039E-11 |
| 11 | 0 | -1.3225E-04 | -3.53172E-07 | -1.27746E-08 | 3.31549E-10 |
| 18 | 0 | -2.39659E-05 | -6.93775E-07 | 1.20559E-08 | -1.88442E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.47 | mm | 0.0091 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 31.45 | mm | 0.126 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 43.61 | mm | 0.174 | printed | lens table of Example 5 in text.md |
| f_4 | focal length | position 4 | 23.84 | mm | 0.0954 | printed | lens table of Example 5 in text.md |
| f_5 | focal length | position 5 | 37.73 | mm | 0.151 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
