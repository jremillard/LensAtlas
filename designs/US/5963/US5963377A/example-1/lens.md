# Zoom lens, 8 elements, 8.2 to 27 mm, f/4.12 to 8.24

- lens: US5963377A/example-1
- source: US5963377A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.2 to 27
- f_number: 4.12 to 8.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system for video shooting". It has
8 elements and 3 aspheric surfaces. The focal length is 8.2 to 27 mm at f/4.12 to 8.24. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 8.2 | 4.12 | not given | 5.831 | 3.351 | 0.2 | 0.584428 |
| 2 | 15 | 6.1 | not given | 3.163 | 1.809 | 7.111 | 0.583049 |
| 3 | 27 | 8.24 | not given | 0.427 | 1.784 | 15.172 | 0.587122 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.224 | 0.5 | 1.801 / 46.54 | element 1 |
| 2 | 5.757 | 0.7 | air |  |
| 3 | 6.528 | 1.45 | 1.8335 / 21 | element 2 |
| 4 | 14.092 | d4 | air |  |
| 5 | infinity | 1.308 | air |  |
| 6 | 3.715 | 1.25 | 1.57885 / 69.57 | element 3, asphere |
| 7 | -63.854 | 0.1 | air | asphere |
| 8 | 308.501 | 0.981 | 1.84666 / 23.82 | element 4 |
| 9 | 4.385 | 0.435 | air |  |
| 10 | 8.637 | 1.095 | 1.65446 / 33.86 | element 5 |
| 11 | -7.37 | 0.569 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -18.214 | 1 | 1.5834 / 30.23 | element 6, asphere |
| 14 | -6.471 | 1 | air |  |
| 15 | -3.812 | 0.31 | 1.78831 / 47.32 | element 7 |
| 16 | -21.539 | d16 | air |  |
| 17 | infinity | 4 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.2 | air |  |
| 19 | infinity | 0.8 | 1.7725 / 49.77 | element 8 |
| 20 | -11.111 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -8.1615E-04 | 8.45E-05 | -7.7756E-05 | 1.3292E-05 | -1.2185E-06 |
| 7 | 0 | 1.847E-03 | -1.0277E-05 | -4.7766E-05 | 8.244E-06 | -8.4956E-07 |
| 13 | 0 | 1.245E-03 | -1.7142E-04 | 5.854E-05 | -6.4512E-06 | 3.5323E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.2 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
