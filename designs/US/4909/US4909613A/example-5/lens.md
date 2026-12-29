# Zoom lens, 10 elements, 36 to 102 mm, f/3.5 to 9.92

- lens: US4909613A/example-5
- source: US4909613A
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.5 to 9.92
- half_field_deg: 30.6 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 36 to 102 mm at f/3.5 to 9.92, with a half field of 30.6 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 30.6 | 4.258 | 12.176 | 0.752959 |
| 2 | 60.597 | not given | not given | 4.404 | 4.952 | 22.085427 |
| 3 | 102 | 9.92 | 12 | 3.998 | 0.797 | 57.233461 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.226 | 2.22 | 1.80518 / 25.5 | element 1 |
| 2 | 59.249 | 3.14 | air |  |
| 3 | -30.273 | 3.82 | 1.835 / 43 | element 2, asphere |
| 4 | 223.875 | d4 | air |  |
| 5 | 32.631 | 2.5 | 1.58913 / 61.3 | element 3, asphere |
| 6 | -16.103 | 1 | 1.834 / 37.3 | element 4 |
| 7 | -98.744 | 0.3 | air |  |
| 8 | 29.645 | 0.94 | 1.8503 / 32.2 | element 5 |
| 9 | 17.42 | 0.3 | air |  |
| 10 | 20.928 | 3 | 1.64 / 60.2 | element 6 |
| 11 | -22.16 | d11 | air | asphere |
| 12 | -105.309 | 3.58 | 1.5927 / 35.5 | element 7 |
| 13 | -22.641 | 2.53 | air |  |
| 14 | -25.053 | 1.15 | 1.7725 / 49.6 | element 8 |
| 15 | 108.632 | 5.9 | air |  |
| 16 | -14.919 | 1.6 | 1.7725 / 49.6 | element 9 |
| 17 | -1467.144 | 4.5 | 1.84666 / 23.8 | element 10 |
| 18 | -39.513 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.84868E-06 | -7.19719E-08 | 1.26272E-09 |
| 5 | 0 | -1.42765E-06 | -6.50791E-08 | -2.75008E-09 |
| 11 | 0 | 1.50258E-05 | 9.85356E-08 | -4.51324E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 60.597 | mm | 0.242 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.5 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- The same lens with d4 fixed at 4.258: d11 is 12.176, 4.998 and 0.734 for the same focal lengths.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
