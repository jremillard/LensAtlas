# Zoom lens, 18 elements, 17.51 to 82.45 mm, f/3.6 to 5.77

- lens: US7126758B2/embodiment-1
- source: US7126758B2
- example: Embodiment 1, table 1 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.51 to 82.45
- f_number: 3.6 to 5.77
- half_field_deg: 37.7 to 9.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 18 elements and 2 aspheric surfaces. The focal length is 17.51 to 82.45 mm
at f/3.6 to 5.77, with a half field of 37.7 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d18 | d21 | d24 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.51 | 3.6 | 37.7 | 2.49 | 15.14 | 1 | 1.5 | 3.04 | 12.33 | 35 |
| 2 | 35 | not given | not given | 13.68 | 6.94 | 3.2 | 5.38 | 3.04 | 6.24 | 43.27 |
| 3 | 82.45 | 5.77 | 9.1 | 29.07 | 1.22 | 3.6 | 9.23 | 3.04 | 2 | 48.34 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.374 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 49.289 | 7.03 | 1.72916 / 54.7 | element 2 |
| 3 | 530.863 | 0.13 | air |  |
| 4 | 44.189 | 5.17 | 1.7725 / 49.6 | element 3 |
| 5 | 123.773 | d5 | air |  |
| 6 | 92.506 | 0.05 | 1.52421 / 51.4 | element 4, asphere |
| 7 | 81.956 | 1 | 1.83481 / 42.7 | element 5 |
| 8 | 10.675 | 5.23 | air |  |
| 9 | -55.217 | 1 | 1.804 / 46.6 | element 6 |
| 10 | 29.689 | 0.13 | air |  |
| 11 | 17.287 | 5.38 | 1.6398 / 34.5 | element 7 |
| 12 | -20.368 | 0.28 | air |  |
| 13 | -18.241 | 1 | 1.60311 / 60.6 | element 8 |
| 14 | 162.287 | d14 | air |  |
| 15 | infinity | 0.25 | air | stop |
| 16 | 29.99 | 1 | 1.80518 / 25.4 | element 9 |
| 17 | 13.243 | 3.48 | 1.48749 / 70.2 | element 10 |
| 18 | -51.074 | d18 | air |  |
| 19 | 35.922 | 3.6 | 1.59551 / 39.2 | element 11 |
| 20 | -19.381 | 1 | 1.8044 / 39.6 | element 12 |
| 21 | -26.457 | d21 | air |  |
| 22 | -31.694 | 2.53 | 1.7847 / 26.3 | element 13 |
| 23 | -13.486 | 1 | 1.65844 / 50.9 | element 14 |
| 24 | 251.469 | d24 | air |  |
| 25 | -58.921 | 1 | 1.56384 / 60.7 | element 15 |
| 26 | 44.727 | d26 | air |  |
| 27 | 47.283 | 9.13 | 1.58313 / 59.4 | element 16 |
| 28 | -25.454 | 0.15 | air | asphere |
| 29 | 50.278 | 9.26 | 1.497 / 81.5 | element 17 |
| 30 | -20.241 | 1.4 | 1.84666 / 23.9 | element 18 |
| 31 | -205.548 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 9.1164E-06 | -4.9659E-08 | 1.3037E-10 | 0 |
| 28 | 0 | 4.6065E-06 | 5.6601E-09 | -1.5123E-11 | 4.5847E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.51 | mm | 0.07 | printed | Embodiment 1, table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 35 | mm | 0.15 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 1, table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 43.27 | mm | 0.15 | printed | Embodiment 1, table 1 in text.md |
| f_3 | focal length | position 3 | 82.45 | mm | 0.33 | printed | Embodiment 1, table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.34 | mm | 0.15 | printed | Embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the glasses one below the other, without a link to the surfaces: glass 1 stands
  beside surface 1, glass 2 beside surface 2 and so on. The place of each glass was found by trying
  all ways to put them, in the printed order, between the surfaces: only one way gives the printed
  focal lengths of all lens units, and with it the focal lengths of the whole lens and the image
  distances fit at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
