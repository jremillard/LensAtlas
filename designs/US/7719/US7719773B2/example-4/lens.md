# Zoom lens, 13 elements, 5.2 to 35 mm, f/3.57 to 5.85

- lens: US7719773B2/example-4
- source: US7719773B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.2 to 35
- f_number: 3.57 to 5.85
- half_field_deg: 38.9 to 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens unit and imaging apparatus". It has 13
elements and 7 aspheric surfaces. The focal length is 5.2 to 35 mm at f/3.57 to 5.85, with a half
field of 38.9 to 6.8 degrees. The table gives 2 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d22 | d24 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3.57 | 38.9 | 0.889 | 8.566 | 11.188 | 5.424 | 1 | 3.167 | 0.564941 |
| 2 | 35 | 5.85 | 6.8 | 8.828 | 0.628 | 0.5 | 16.113 | 3.485 | 0.682 | 0.553632 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.31032 | 0.7 | 1.92286 / 18.9 | element 1 |
| 2 | 11.25635 | 4.3 | air | asphere |
| 3 | infinity | 8 | 1.883 / 40.76 |  |
| 4 | infinity | 8 | 1.883 / 40.76 |  |
| 5 | infinity | 0.1 | air |  |
| 6 | 85.85108 | 2.71603 | 1.51633 / 64.14 | element 2 |
| 7 | -17.03452 | 0.1 | air |  |
| 8 | 16.20458 | 2.25308 | 1.64 / 60.08 | element 3 |
| 9 | 910.38236 | d9 | air |  |
| 10 | -31.86938 | 0.8 | 2.0033 / 28.27 | element 4 |
| 11 | 9.20213 | 2.94713 | air | asphere |
| 12 | -7.46158 | 1.06977 | 1.58913 / 61.15 | element 5 |
| 13 | 35.36813 | 1.23606 | 1.92286 / 18.9 | element 6 |
| 14 | -16.73301 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 10.71389 | 2.84516 | 1.717 / 47.93 | element 7, asphere |
| 17 | -3109.41267 | 4.32612 | air |  |
| 18 | 11.54987 | 3.02339 | 1.618 / 63.33 | element 8 |
| 19 | -8.68996 | 0.8 | 1.90366 / 31.32 | element 9 |
| 20 | 8.58883 | 0.44713 | air |  |
| 21 | 8.82218 | 2.40401 | 1.48749 / 70.24 | element 10 |
| 22 | -19.30681 | d22 | air | asphere |
| 23 | -104.23069 | 0.8 | 1.92286 / 18.9 | element 11 |
| 24 | 16.11154 | d24 | air | asphere |
| 25 | 21.61061 | 3 | 1.48749 / 70.24 | element 12, asphere |
| 26 | -10.11978 | d26 | air |  |
| 27 | -10.32054 | 0.8 | 1.7725 / 49.6 | element 13, asphere |
| 28 | -12.64506 | 0.1 | air |  |
| 29 | infinity | 0.3 | 1.523 / 58 |  |
| 30 | infinity | 0.1 | air |  |
| 31 | infinity | 0.5 | 1.5 / 64 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.71728E-06 | -3.589E-07 | 1.70392E-09 | 4.11931E-13 |
| 11 | 0 | -1.24369E-04 | 1.1704E-06 | -9.36061E-08 | -1.94537E-09 |
| 16 | 0 | -5.03986E-05 | 1.88819E-07 | -4.04258E-09 | 4.05202E-11 |
| 22 | 0 | 2.35721E-04 | 1.56156E-06 | -1.45635E-07 | 2.75915E-09 |
| 24 | 0 | 3.77794E-04 | 1.16807E-05 | 6.58942E-07 | -4.4728E-08 |
| 25 | 0 | 1.70399E-04 | 2.68367E-05 | 1.09834E-08 | -3.07464E-08 |
| 27 | 0 | 3.5946E-04 | -5.08998E-05 | 1.62131E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also prints the spaces of an intermediate position, without its focal length: d9 5.001,
  d14 4.454, d15 5.755, d22 10.858, d24 3.351, d26 0.816.
