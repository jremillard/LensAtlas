# Zoom lens, 7 elements, 28.381 to 54.875 mm, f/4 to 7.8

- lens: US5633760A/embodiment-f-lens-table-15
- source: US5633760A
- example: Embodiment f lens table 15, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.381 to 54.875
- f_number: 4 to 7.8
- half_field_deg: 38.5 to 21.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 28.381 to 54.875 mm at f/4 to 7.8, with a half field of 38.5 to 21.95
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.3812 | 4 | 38.5 | 10.8869 | 6.72627 |
| 2 | 40.1844 | not given | not given | 6.1007 | 19.240784 |
| 3 | 54.8748 | 7.8 | 21.95 | 3.0198 | 34.816265 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200.393 | 1.507 | 1.7424 / 49.4 | element 1, asphere |
| 2 | 25.2981 | 1.8837 | air | asphere |
| 3 | 32.5403 | 2.386 | 1.66755 / 42 | element 2 |
| 4 | -21.6035 | 0.3767 | air |  |
| 5 | -15.1449 | 1.2558 | 1.80384 / 33.9 | element 3 |
| 6 | 14.7519 | 4.1441 | 1.57501 / 41.6 | element 4 |
| 7 | -17.8386 | 0.1256 | air |  |
| 8 | 62.53 | 4.3953 | 1.5186 / 70.1 | element 5 |
| 9 | -12.946 | 1.507 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -59.0741 | 4.3953 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -45.843 | 5.9023 | air |  |
| 13 | -9.9459 | 1.2558 | 1.67003 / 47.1 | element 7 |
| 14 | -38.1003 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -401.9 | 6.736E-06 | 5.173E-08 | -8.493E-10 | 1.111E-11 |
| 2 | 10.64 | 5.483E-05 | 1.729E-07 | -4.906E-09 | 8.36E-11 |
| 11 | -1.6775 | 4.204E-05 | 2.786E-07 | -2.928E-10 | 3.002E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3812 | mm | 0.114 | printed | lens table of Embodiment f lens table 15 in text.md |
| f_2 | focal length | position 2 | 40.1844 | mm | 0.161 | printed | lens table of Embodiment f lens table 15 in text.md |
| f_3 | focal length | position 3 | 54.8748 | mm | 0.219 | printed | lens table of Embodiment f lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
