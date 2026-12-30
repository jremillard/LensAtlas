# Camera lens with inner focusing, 17.34 mm, f/1.72

- lens: US8654448B2/example-5
- source: US8654448B2
- example: Example 5, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.34 to None
- f_number: 1.72 to None
- half_field_deg: 34.09 to None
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
| 1 | infinity | 17.34 | 1.72 | 34.09 | 5.11 | 2 |
| 2 | 509.51 | not given | not given | not given | 4.5 | 2.62 |
| 3 | 141.42 | not given | not given | not given | 3.02 | 4.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.444 | 1.4 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 14.197 | 7 | air | asphere |
| 3 | 29.271 | 3.35 | 1.91082 / 35.25 | element 2 |
| 4 | 262.593 | 1.37 | air |  |
| 5 | 19.598 | 4.26 | 1.88300 / 40.76 | element 3 |
| 6 | -38.817 | 1.2 | 1.64769 / 33.79 | element 4 |
| 7 | 12.762 | 3.25 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -9.222 | 1.08 | 1.74077 / 27.79 | element 5 |
| 10 | 48.315 | 3.45 | 1.78800 / 47.37 | element 6 |
| 11 | -16.098 | 0.15 | air |  |
| 12 | 44.265 | 4.48 | 1.74320 / 49.29 | element 7, asphere |
| 13 | -16.888 | d13 | air | asphere |
| 14 | -90.718 | 1.2 | 1.59270 / 35.31 | element 8 |
| 15 | 98.927 | 0.15 | air |  |
| 16 | 108.834 | 3 | 1.49700 / 81.54 | element 9 |
| 17 | -46.968 | 11.29 | air |  |
| 18 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 19 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 1.695 | -1.3735E-05 | -2.77124E-09 | 0 |
| 2 | -0.745 | 8.54124E-06 | -3.52897E-08 | 0 |
| 12 | 1.135 | -1.94599E-05 | 9.04736E-08 | -4.25344E-10 |
| 13 | -2.096 | -1.11021E-05 | 5.60527E-08 | -2.1339E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.34 | mm | 0.0694 | printed | Example 5 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.75 | mm | 0.0044 | printed | the last thickness of the table |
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
