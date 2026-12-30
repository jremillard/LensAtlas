# Camera lens with inner focusing, 16.02 mm, f/1.72

- lens: US8947793B2/example-1
- source: US8947793B2
- example: Example 1, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16.02 to None
- f_number: 1.72 to None
- half_field_deg: 36.49 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A wide camera lens by Olympus. To focus, only one single lens behind the stop moves.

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

| position | object distance | focal length | F-number | half field (deg) | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | infinity | 16.02 | 1.72 | 36.49 | 2.47 | 4.59 |
| 2 | 467.86 | not given | not given | not given | 3.3 | 3.76 |
| 3 | 139.43 | not given | not given | not given | 5.21 | 1.85 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.745 | 1 | 1.60300 / 65.44 | element 1 |
| 2 | 11.316 | 2.85 | air |  |
| 3 | 58.287 | 1.2 | 1.68893 / 31.08 | element 2, asphere |
| 4 | 26.72 | 4.67 | air | asphere |
| 5 | 16.11 | 2.78 | 1.92286 / 20.88 | element 3 |
| 6 | 53.78 | 1 | 1.58144 / 40.75 | element 4 |
| 7 | 23.507 | 4.18 | air |  |
| 8 | infinity | 3.78 | air | stop |
| 9 | -10.768 | 1 | 1.92286 / 20.88 | element 5 |
| 10 | 56.607 | 4.12 | 1.83481 / 42.71 | element 6 |
| 11 | -16.919 | 0.1 | air |  |
| 12 | 35.628 | 4.44 | 1.80610 / 40.92 | element 7, asphere |
| 13 | -20.176 | d13 | air | asphere |
| 14 | 39.086 | 1 | 1.68893 / 31.07 | element 8 |
| 15 | 17 | d15 | air |  |
| 16 | 33.338 | 3.8 | 1.80610 / 40.92 | element 9, asphere |
| 17 | -186.188 | 12.76 | air | asphere |
| 18 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 19 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 26.612 | 3.06498E-04 | -3.00399E-06 | 1.42771E-08 | 6.05212E-11 | -1.18433E-12 |
| 4 | 1.305 | 3.21226E-04 | -2.66717E-06 | -2.96071E-09 | 3.39774E-10 | -3.41764E-12 |
| 12 | 0 | -3.80048E-05 | 4.9563E-07 | -5.02094E-09 | 2.18585E-11 | 0 |
| 13 | 0 | 1.71864E-05 | 4.31519E-07 | -4.84879E-09 | 2.20282E-11 | 0 |
| 16 | 0 | 2.91468E-05 | 1.40438E-07 | 2.92331E-09 | -6.23715E-11 | 2.90363E-13 |
| 17 | 0 | 3.25935E-05 | -1.84853E-07 | 8.71138E-09 | -1.15676E-10 | 4.72611E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.02 | mm | 0.0641 | printed | Example 1 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.75 | mm | 0.003 | printed | the last thickness of the table |
| bf_3 | paraxial image distance from the last surface | position 3 | 0.75 | mm | 0.0055 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is printed as "Magnification is -1/10", without an object distance. The object distance
  is calculated so that the image stays in its place. The magnification is then about -1/30, so the
  printed value seems to be a misprint.
- Position 3 is printed as 200 mm from object to image. The object distance is this minus the length
  of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
