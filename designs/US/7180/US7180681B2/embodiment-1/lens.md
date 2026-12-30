# Zoom lens, 11 elements, 5.23 to 49.87 mm, f/1.68 to 2.46

- lens: US7180681B2/embodiment-1
- source: US7180681B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.23 to 49.87
- f_number: 1.68 to 2.46
- half_field_deg: 31 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Varifocal lens with independent image plane
position adjustment". It has 11 elements and 2 aspheric surfaces. The focal length is 5.23 to 49.87
mm at f/1.68 to 2.46, with a half field of 31 to 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.23 | 1.68 | 31 | 0.48 | 20.42 | 5.302 | 4 | 0.877706 |
| 2 | 27.55 | 2.14 | 6 | 14.787 | 6.113 | 1.514 | 7.788 | 0.877529 |
| 3 | 49.87 | 2.46 | 3 | 18.602 | 2.298 | 5.366 | 3.936 | 0.877319 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.8516 | 1.11 | 1.84666 / 23.8 | element 1 |
| 2 | 24.8838 | 5.55 | 1.497 / 81.5 | element 2 |
| 3 | -63.8774 | 0.1 | air |  |
| 4 | 21.1367 | 3.11 | 1.67003 / 47.2 | element 3 |
| 5 | 79.9995 | d5 | air |  |
| 6 | 67.5283 | 0.67 | 1.804 / 46.6 | element 4 |
| 7 | 7.3506 | 2.78 | air |  |
| 8 | -9.4119 | 0.65 | 1.8061 / 33.3 | element 5 |
| 9 | 9.4119 | 2.5 | 1.92286 / 18.9 | element 6 |
| 10 | -40.0974 | d10 | air |  |
| 11 | 11.3115 | 4.592 | 1.48749 / 70.2 | element 7 |
| 12 | -11.3115 | 2.287 | 1.834 / 37.2 | element 8 |
| 13 | -32.5901 | d13 | air |  |
| 14 | 12.3065 | 4.584 | 1.58913 / 61.1 | element 9, asphere |
| 15 | -23.5061 | 0.857 | air | asphere |
| 16 | infinity | 3.88 | 1.72825 / 28.5 | element 10 |
| 17 | 7.2979 | 0.2 | air |  |
| 18 | 8.5135 | 3.43 | 1.51633 / 64.1 | element 11 |
| 19 | -30.538 | d19 | air |  |
| 20 | infinity | 4 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -0.580477 | -4.67515E-05 | -9.60256E-05 | 7.17586E-06 | -2.78379E-06 | -1.68451E-06 | 8.8239E-07 | -1.53509E-07 |
| 15 | -0.083924 | -2.3336E-04 | 3.12605E-04 | -6.67354E-05 | 8.84521E-06 | -5.59827E-06 | 2.38151E-06 | -4.26365E-07 |

| surface | A10 |
|---|---|
| 14 | 7.95386E-09 |
| 15 | 2.59202E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.23 | mm | 0.0209 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 27.55 | mm | 0.11 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 49.87 | mm | 0.199 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group (surfaces 10 and 11).
  Its distance is not printed.
