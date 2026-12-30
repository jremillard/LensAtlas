# Zoom lens, 7 elements, 39.135 to 101.834 mm, f/4.6

- lens: US5576891A/embodiment-6
- source: US5576891A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.135 to 101.834
- f_number: 4.6
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.135 to 101.834 mm at f/4.6, with a half field of 28.4 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.135 | 4.6 | 28.4 | 15.99 | 7.000752 |
| 2 | 63.14 | not given | not given | 7.66 | 30.813511 |
| 3 | 101.834 | not given | 12 | 2.5 | 69.196709 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.953 | 2.17 | 1.56732 / 42.84 | element 1 |
| 2 | 29.138 | 1.82 | air |  |
| 3 | -17.728 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 14.462 | 4.18 | 1.58913 / 61.25 | element 3 |
| 5 | -21.904 | 0.7 | air | asphere |
| 6 | 57.954 | 3.5 | 1.58313 / 59.46 | element 4 |
| 7 | -17.41 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -83.199 | 3.36 | 1.70154 / 41.15 | element 5 |
| 10 | -19.983 | 2.46 | air | asphere |
| 11 | -13.845 | 1.5 | 1.7433 / 49.22 | element 6 |
| 12 | -426.128 | 2.94 | air |  |
| 13 | -21.051 | 1.8 | 1.5168 / 64.2 | element 7 |
| 14 | -42.895 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.45927 | 1.15156E-05 | -6.4269E-08 | 2.95151E-09 | -1.90111E-11 |
| 10 | 0.5294 | -9.19464E-06 | -4.02511E-08 | -7.62756E-10 | 2.3735E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.135 | mm | 0.157 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 63.14 | mm | 0.253 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 101.834 | mm | 0.407 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
