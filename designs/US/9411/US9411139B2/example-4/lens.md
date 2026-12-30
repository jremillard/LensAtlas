# Camera lens with inner focusing, 34.4 mm, f/1.44

- lens: US9411139B2/example-4
- source: US9411139B2
- example: Example 4, in text.md
- type: camera lens, prime
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34.4 to None
- f_number: 1.44 to None
- half_field_deg: 22.4 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A fast camera lens by Konica Minolta. To focus, a group behind the stop moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | infinity | 34.4 | 1.44 | 22.4 | 2.26 | 11.78 |
| 2 | 228 | not given | not given | not given | 8.44 | 5.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30 | 1 | 1.67270 / 32.17 | element 1 |
| 2 | 19.474 | 3.94 | air |  |
| 3 | 21.515 | 5.59 | 1.92286 / 20.88 | element 2 |
| 4 | 45.016 | 0.1 | air |  |
| 5 | 22.053 | 1.22 | 1.84666 / 23.78 | element 3 |
| 6 | 14.782 | 12.77 | air |  |
| 7 | -28.352 | 0.9 | 1.72825 / 28.32 | element 4 |
| 8 | 23.192 | 0.01 | 1.51400 / 42.84 | element 5 |
| 9 | 23.192 | 7.96 | 1.72916 / 54.67 | element 6 |
| 10 | -35.235 | 3.94 | air |  |
| 11 | 51.59 | 5.78 | 1.74320 / 49.29 | element 7, asphere |
| 12 | -42.476 | 0.8 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 46.705 | 1 | 1.58313 / 59.38 | element 8, asphere |
| 15 | 19.564 | d15 | air | asphere |
| 16 | 284.383 | 0.9 | 1.67270 / 32.17 | element 9 |
| 17 | 22.552 | 5.93 | 1.88300 / 40.80 | element 10 |
| 18 | -58.149 | 0.1 | air |  |
| 19 | 29.602 | 4.41 | 1.72825 / 28.32 | element 11 |
| 20 | 19.224 | 17.33 | air |  |
| 21 | infinity | 1.5 | 1.52249 / 59.48 | filter |
| 22 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -9.504E-06 | -8.664E-09 | 5.115E-12 |
| 12 | 0 | -3.877E-06 | -5.691E-09 | -1.066E-11 |
| 14 | 0 | -5.134E-07 | -3.927E-08 | 4.501E-11 |
| 15 | 0 | 3.621E-06 | -4.895E-08 | -5.911E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.4 | mm | 0.138 | printed | Example 4 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.8 | mm | 0.007 | printed | the last thickness of the table |
| bf_2 | paraxial image distance from the last surface | position 2 | 0.8 | mm | 0.16 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the free diameter of the stop: 13.051 mm.
- For the near object the image lies up to 0.3 mm behind the printed place. The patent does not tell
  from which point it measures the object distance; the table counts it from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
