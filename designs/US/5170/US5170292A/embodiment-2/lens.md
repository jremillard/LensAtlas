# Zoom lens, 12 elements, 24 to 45 mm, f/4.18 to 5.65

- lens: US5170292A/embodiment-2
- source: US5170292A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 45
- f_number: 4.18 to 5.65
- half_field_deg: 41 to 25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 12
elements and 2 aspheric surfaces. The focal length is 24 to 45 mm at f/4.18 to 5.65, with a half
field of 41 to 25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 24 | 4.18 | 41 | 4.52 | 6.39 | 14 | 6.633067 |
| 2 | 32.8 | not given | not given | 12 | 5.84 | 7.36 | 19.346903 |
| 3 | 45 | 5.65 | 25 | 21.54 | 3.58 | 2.01 | 37.501827 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.798 | 1.6 | 1.834 / 37.16 | element 1 |
| 2 | 26.137 | 14.5 | air | asphere |
| 3 | 41.949 | 7.68 | 1.603 / 65.48 | element 2 |
| 4 | -57.027 | d4 | air |  |
| 5 | -48.488 | 1.4 | 1.83481 / 42.72 | element 3 |
| 6 | 20.671 | 0.85 | air |  |
| 7 | 27.493 | 3.85 | 1.80518 / 25.43 | element 4 |
| 8 | -68.388 | 6.167 | air |  |
| 9 | 29.294 | 2.15 | 1.6968 / 56.49 | element 5 |
| 10 | 62.017 | 1.1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -254.813 | 1.25 | 1.834 / 37.16 | element 6 |
| 13 | 27.513 | 0.2 | air |  |
| 14 | 30.527 | 4.85 | 1.51728 / 69.56 | element 7 |
| 15 | -22.511 | 0.2 | air |  |
| 16 | 96.238 | 3.25 | 1.804 / 46.57 | element 8 |
| 17 | -30.954 | 1.38 | air |  |
| 18 | -19.483 | 1.25 | 1.7847 / 26.22 | element 9 |
| 19 | 286.545 | 0.35 | air |  |
| 20 | 210.745 | 4 | 1.618 / 63.38 | element 10 |
| 21 | -22.361 | d21 | air |  |
| 22 | -36.926 | 3.55 | 1.84666 / 23.78 | element 11 |
| 23 | -20.731 | 2.729 | air |  |
| 24 | -17.605 | 1.55 | 1.788 / 47.38 | element 12, asphere |
| 25 | 112.513 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.4692E-08 | 8.283E-10 | -1.0559E-11 | 8.1596E-15 |
| 24 | 0 | 6.5257E-06 | 2.5092E-09 | 6.6515E-12 | -2.0944E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 32.8 | mm | 0.131 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 33.5449), `f_3`
  (calculated 48.0351). The printed spaces and these focal lengths do not fit together; one of the
  numbers of this table is probably misprinted.
