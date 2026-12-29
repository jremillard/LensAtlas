# Zoom lens, 14 elements, 22.6 to 78 mm, f/4.1 to 5.73

- lens: US6266189B1/embodiment-7
- source: US6266189B1
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.6 to 78
- f_number: 4.1 to 5.73
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensating
function". It has 14 elements and 3 aspheric surfaces. The focal length is 22.6 to 78 mm at f/4.1 to
5.73. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 22.6 | 4.1 | not given | 1.845 | 9.859 | 5.3 | 31.697605 |
| 2 | 50.5 | 5.31 | not given | 12.466 | 4.319 | 1.467 | 46.456392 |
| 3 | 78 | 5.73 | not given | 19.246 | 2 | 1 | 49.719469 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.692 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 51.521 | 6.55 | 1.58913 / 61.11 | element 2 |
| 3 | -185.231 | 0.1 | air |  |
| 4 | 27.634 | 4.25 | 1.713 / 53.93 | element 3 |
| 5 | 57.348 | d5 | air |  |
| 6 | 51.452 | 1.1 | 1.8042 / 46.5 | element 4 |
| 7 | 10.185 | 4.4 | air |  |
| 8 | -30.276 | 0.95 | 1.7545 / 51.57 | element 5 |
| 9 | 20.585 | 0.3 | air |  |
| 10 | 16.78 | 3.7 | 1.75 / 25.14 | element 6 |
| 11 | -38.497 | 0.94 | air |  |
| 12 | -14.318 | 1.3 | 1.6968 / 56.47 | element 7 |
| 13 | -47.972 | d13 | air | stop |
| 14 | infinity | 0.5 | air |  |
| 15 | 32.322 | 1.5 | 1.62041 / 60.29 | element 8 |
| 16 | -24.847 | 0.5 | air | asphere |
| 17 | -24.847 | 1.31 | 1.62041 / 60.29 | element 9, asphere |
| 18 | -24.706 | 0.11 | air |  |
| 19 | 24.077 | 4.71 | 1.51742 / 52.15 | element 10 |
| 20 | -12.877 | 1.36 | 1.80741 / 31.59 | element 11 |
| 21 | 133.539 | d21 | air |  |
| 22 | 35.194 | 4.82 | 1.51823 / 58.96 | element 12 |
| 23 | -17.079 | 1.47 | air |  |
| 24 | -125.833 | 0.1 | 1.5179 / 52.31 | element 13, asphere |
| 25 | -56.309 | 1.4 | 1.805 / 40.97 | element 14 |
| 26 | 39.727 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | 3.3E-05 | 0 | 0 | 0 | 0 |
| 17 | 0 | 3.3E-05 | 0 | 0 | 0 | 0 |
| 24 | 0 | -1.0469E-04 | -3.4301E-07 | -5.3437E-10 | -1.4584E-11 | -7.5981E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.6 | mm | 0.0904 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 50.5 | mm | 0.202 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
