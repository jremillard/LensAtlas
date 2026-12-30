# Camera lens with inner focusing, 17.27 mm, f/1.72

- lens: US8654448B2/example-1
- source: US8654448B2
- example: Example 1, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.27 to None
- f_number: 1.72 to None
- half_field_deg: 34.31 to None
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d7 | d12 |
|---|---|---|---|---|---|---|
| 1 | infinity | 17.27 | 1.72 | 34.31 | 6.61 | 1.6 |
| 2 | 517.26 | not given | not given | not given | 6.15 | 2.06 |
| 3 | 146.43 | not given | not given | not given | 5.07 | 3.14 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.296 | 1 | 1.51823 / 58.90 | element 1 |
| 2 | 16.235 | 4.37 | air |  |
| 3 | 21.796 | 4.78 | 1.80610 / 40.92 | element 2, asphere |
| 4 | -32.981 | 0.64 | air | asphere |
| 5 | -28.404 | 1 | 1.72825 / 28.46 | element 3 |
| 6 | -75.46 | 1.99 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -9.069 | 0.7 | 1.59270 / 35.31 | element 4 |
| 9 | 13.49 | 4.2 | 1.74320 / 49.34 | element 5 |
| 10 | -29.061 | 0.24 | air |  |
| 11 | 63.973 | 3.96 | 1.74320 / 49.29 | element 6, asphere |
| 12 | -13.234 | d12 | air | asphere |
| 13 | -33.627 | 0.7 | 1.66680 / 33.05 | element 7 |
| 14 | 21.161 | 5.22 | 1.80610 / 40.92 | element 8 |
| 15 | -21.817 | 0.22 | air |  |
| 16 | -22.219 | 0.7 | 1.64769 / 33.79 | element 9, asphere |
| 17 | 390.353 | 10.81 | air | asphere |
| 18 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 19 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.41601E-05 | 1.34301E-07 | 1.90055E-10 | 1.10342E-11 |
| 4 | 0 | 1.62019E-05 | 6.88014E-08 | 1.04347E-10 | 0 |
| 11 | 0 | -3.67593E-05 | 4.77634E-07 | -8.8479E-09 | 4.07579E-12 |
| 12 | 0 | 9.93764E-05 | 3.98206E-07 | -5.72132E-09 | 8.15583E-12 |
| 16 | 0 | 1.88114E-04 | -3.89115E-06 | 3.147E-08 | -7.59619E-11 |
| 17 | 0 | 1.75313E-04 | -3.76695E-06 | 3.58444E-08 | -1.10025E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.27 | mm | 0.0691 | printed | Example 1 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.75 | mm | 0.003 | printed | the last thickness of the table |
| bf_3 | paraxial image distance from the last surface | position 3 | 0.75 | mm | 0.0092 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is printed as "Magnification is -1/10", without an object distance. The object distance
  is calculated so that the image stays in its place. The magnification is then about -1/30, so the
  printed value seems to be a misprint.
- Position 3 is printed as 200 mm from object to image. The object distance is 200 mm minus the
  length of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
