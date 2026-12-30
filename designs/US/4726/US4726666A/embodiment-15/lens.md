# Zoom lens for a 35 mm camera, 7 elements, 42.02 to 72 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-15
- source: US4726666A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 42.02 to 72
- f_number: 3.6 to 4.6
- half_field_deg: 28.5 to 16.5
- wavelength_um: 0.5876
- reading: AI

## Description

A standard zoom lens for a 35 mm camera with two groups, a negative one in front and a positive one
behind. The last lens is thin and has two aspheric faces. 7 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|
| 1 | 42.02 | 3.6 | 28.5 | 28.3 | 39.54 |
| 2 | 55.14 | not given | not given | 12.7 | 46.62 |
| 3 | 72 | 4.6 | 16.5 | 1 | 55.72 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2288.753 | 1.6 | 1.71700 / 47.9 | element 1 |
| 2 | 26.014 | 4.77 | air |  |
| 3 | 30.391 | 3.5 | 1.71736 / 29.5 | element 2 |
| 4 | 63.33 | d4 | air |  |
| 5 | 27.284 | 3 | 1.60311 / 60.7 | element 3 |
| 6 | -435.268 | 0.2 | air |  |
| 7 | 20.258 | 3 | 1.58913 / 61.0 | element 4 |
| 8 | 79.682 | 3 | air |  |
| 9 | 310.062 | 5.99 | 1.80518 / 25.4 | element 5 |
| 10 | 16.079 | 4.06 | air |  |
| 11 | -68.43 | 1.2 | 1.67003 / 47.3 | element 6, asphere |
| 12 | -96.486 | 0.5 | air | asphere |
| 13 | 37.726 | 2.5 | 1.68893 / 31.1 | element 7 |
| 14 | -673.486 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 | 5.45002 | -1.58378E-06 | -2.75146E-08 | -1.87825E-07 | -2.1065E-08 | 1.51872E-12 | 3.16137E-10 | 4.99426E-11 | 2.48801E-12 | -7.8854E-13 |
| 12 | -34.6966 | 1.36769E-05 | -1.55368E-06 | -4.89078E-08 | 1.0005E-08 | 1.04251E-09 | -3.20831E-11 | -1.62683E-11 | -4.06183E-13 | 6.63433E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 42.02 | mm | 0.1681 | printed | table of embodiment 15 in text.md |
| f_2 | focal length | position 2 | 55.14 | mm | 0.2206 | printed | table of embodiment 15 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | table of embodiment 15 in text.md |
| bf_1 | back focal distance | position 1 | 39.54 | mm | 0.119 | printed | table of embodiment 15 in text.md |
| bf_2 | back focal distance | position 2 | 46.62 | mm | 0.14 | printed | table of embodiment 15 in text.md |
| bf_3 | back focal distance | position 3 | 55.72 | mm | 0.167 | printed | table of embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the exponents 4 to 12, odd ones among them, as printed.
- The printed focal lengths of the two groups, -71.45 and 38.55 mm, follow from the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
