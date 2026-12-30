# Zoom lens, 13 elements, 3.92 to 55.46 mm

- lens: US10502937B2/example-13
- source: US10502937B2
- example: Example 13, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.92 to 55.46
- f_number: not given
- half_field_deg: 46.55 to 3.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 13 elements with spherical surfaces only. The focal length
is 3.92 to 55.46 mm, with a half field of 46.55 to 3.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d18 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.92 | not given | 46.55 | 0.7 | 38.905 | 24.352 | 1.892 | 3.458 | 6.059759 |
| 2 | 13.9 | not given | 15.55 | 20.317 | 19.288 | 5.053 | 8.146 | 16.503 | 6.059356 |
| 3 | 55.46 | not given | 3.95 | 38.205 | 1.4 | 1.2 | 21.502 | 7 | 6.063251 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.456 | 1.589 | 1.92119 / 23.96 | element 1 |
| 2 | 33.488 | 0.413 | air |  |
| 3 | 34.295 | 6.8 | 1.51633 / 64.14 | element 2 |
| 4 | 217.717 | 0.25 | air |  |
| 5 | 41.416 | 4.764 | 1.91082 / 35.25 | element 3 |
| 6 | 346.391 | d6 | air |  |
| 7 | 371.527 | 0.95 | 1.788 / 47.37 | element 4 |
| 8 | 10.9 | 5.8 | air |  |
| 9 | -189.736 | 0.8 | 1.85135 / 40.1 | element 5, conic |
| 10 | 15.416 | 4.653 | air | conic |
| 11 | 43.038 | 2.769 | 1.92286 / 20.88 | element 6 |
| 12 | -130 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 21.109 | 4.279 | 1.8061 / 40.88 | element 7, conic |
| 15 | -580.407 | 5.759 | air | conic |
| 16 | 25.99 | 0.65 | 1.85478 / 24.8 | element 8 |
| 17 | 10.515 | 5.15 | 1.497 / 81.54 | element 9 |
| 18 | -31.477 | d18 | air |  |
| 19 | -47.449 | 0.898 | 1.58313 / 59.38 | element 10, conic |
| 20 | 12.359 | d20 | air | conic |
| 21 | 13.38 | 3.8 | 1.58313 / 59.38 | element 11, conic |
| 22 | -400 | 3.558 | air | conic |
| 23 | 18.929 | 0.6 | 2.001 / 29.13 | element 12 |
| 24 | 8.4 | 6.414 | 1.618 / 63.4 | element 13 |
| 25 | -26.14 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 9 | -1 |
| 10 | -1 |
| 14 | -1 |
| 15 | -1 |
| 19 | -1 |
| 20 | -1 |
| 21 | -1 |
| 22 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.92 | mm | 0.0157 | printed | lens table of Example 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.061 | mm | 0.0242 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 13.9 | mm | 0.0556 | printed | lens table of Example 13 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.061 | mm | 0.0242 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 55.46 | mm | 0.222 | printed | lens table of Example 13 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.061 | mm | 0.0277 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
