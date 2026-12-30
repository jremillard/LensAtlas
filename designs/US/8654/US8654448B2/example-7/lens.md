# Camera lens with inner focusing, 17.11 mm, f/1.72

- lens: US8654448B2/example-7
- source: US8654448B2
- example: Example 7, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.11 to None
- f_number: 1.72 to None
- half_field_deg: 34.69 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A wide camera lens by Olympus. To focus, only the middle group behind the stop moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | infinity | 17.11 | 1.72 | 34.69 | 7.55 | 1.89 |
| 2 | 506.2 | not given | not given | not given | 7.03 | 2.41 |
| 3 | 146.37 | not given | not given | not given | 5.84 | 3.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 672.764 | 1.2 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 14.063 | 2.25 | air | asphere |
| 3 | 17.686 | 1.2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 12.707 | 0.88 | air | asphere |
| 5 | 17.675 | 5.13 | 1.88300 / 40.76 | element 3 |
| 6 | -26.463 | 1 | 1.59270 / 35.31 | element 4 |
| 7 | 406.919 | 2.06 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -8.299 | 0.8 | 1.75520 / 27.51 | element 5 |
| 10 | 1136.001 | 3.87 | 1.72916 / 54.68 | element 6 |
| 11 | -12.587 | 0.2 | air |  |
| 12 | 41.43 | 5 | 1.69350 / 53.21 | element 7, asphere |
| 13 | -16.249 | d13 | air | asphere |
| 14 | -1971.283 | 2.91 | 1.91082 / 35.25 | element 8 |
| 15 | -28.677 | 1 | 1.64769 / 33.79 | element 9 |
| 16 | 47.347 | 11.86 | air |  |
| 17 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 18 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -10.003 | -1.10225E-05 | 1.37365E-07 | -5.06683E-10 |
| 2 | 0.542 | -6.97776E-05 | -5.14847E-08 | 6.34945E-09 |
| 3 | -3.22 | -2.9344E-04 | 3.6334E-06 | -1.64868E-08 |
| 4 | 0.399 | -4.12598E-04 | 3.90113E-06 | -3.28816E-08 |
| 12 | -2.867 | -2.40751E-05 | 8.31714E-08 | -1.04702E-11 |
| 13 | -0.777 | 2.17646E-05 | -5.83764E-08 | 4.83531E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.11 | mm | 0.0684 | printed | Example 7 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.75 | mm | 0.003 | printed | the last thickness of the table |
| bf_3 | paraxial image distance from the last surface | position 3 | 0.75 | mm | 0.003 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is printed as "Magnification is -1/10", without an object distance. The object distance
  is calculated so that the image stays in its place. The magnification is then about -1/30, so the
  printed value seems to be a misprint.
- Position 3 is printed as 200 mm from object to image. The object distance is 200 mm minus the
  length of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
