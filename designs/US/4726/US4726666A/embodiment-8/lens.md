# Zoom lens for a 35 mm camera, 7 elements, 42 to 72 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-8
- source: US4726666A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 42 to 72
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
| 1 | 42 | 3.6 | 28.5 | 28.3 | 39.55 |
| 2 | 55.11 | not given | not given | 12.7 | 46.63 |
| 3 | 72 | 4.6 | 16.5 | 1 | 55.74 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.6 | 1.71700 / 47.9 | element 1 |
| 2 | 25.633 | 4.97 | air |  |
| 3 | 30.137 | 3.5 | 1.71736 / 29.5 | element 2 |
| 4 | 62.261 | d4 | air |  |
| 5 | 27.946 | 3 | 1.60311 / 60.7 | element 3 |
| 6 | -226.127 | 0.2 | air |  |
| 7 | 19.624 | 3 | 1.60311 / 60.7 | element 4 |
| 8 | 61.307 | 3 | air |  |
| 9 | 762.31 | 5.5 | 1.80518 / 25.4 | element 5 |
| 10 | 15.329 | 4.46 | air |  |
| 11 | 31.437 | 2.5 | 1.67270 / 32.1 | element 6, asphere |
| 12 | -68.352 | 0.56 | air | asphere |
| 13 | -64.657 | 1 | 1.67003 / 47.3 | element 7 |
| 14 | 1038.338 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 | 11.3884 | -1.08283E-05 | -1.30588E-06 | -1.85365E-07 | -6.87096E-09 | 2.30748E-09 | 5.40297E-10 | -3.41406E-11 | 3.0109E-12 | -1.12265E-12 |
| 12 | -97.6615 | 5.08325E-06 | 4.24355E-07 | 1.43812E-07 | 2.40718E-08 | 2.64234E-09 | 2.01226E-10 | 1.51836E-11 | -2.9129E-12 | 3.07268E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 42 | mm | 0.168 | printed | table of embodiment 8 in text.md |
| f_2 | focal length | position 2 | 55.11 | mm | 0.2204 | printed | table of embodiment 8 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | table of embodiment 8 in text.md |
| bf_1 | back focal distance | position 1 | 39.55 | mm | 0.119 | printed | table of embodiment 8 in text.md |
| bf_2 | back focal distance | position 2 | 46.63 | mm | 0.14 | printed | table of embodiment 8 in text.md |
| bf_3 | back focal distance | position 3 | 55.74 | mm | 0.167 | printed | table of embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the exponents 4 to 12, odd ones among them, as printed.
- The printed focal lengths of the two groups, -71.38 and 38.51 mm, follow from the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
