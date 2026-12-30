# Camera lens with inner focusing, 17.31 mm, f/1.72

- lens: US8654448B2/example-8
- source: US8654448B2
- example: Example 8, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.31 to None
- f_number: 1.72 to None
- half_field_deg: 34.895 to None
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d10 | d15 |
|---|---|---|---|---|---|---|
| 1 | infinity | 17.31 | 1.72 | 34.895 | 6.89 | 1.89 |
| 2 | 507.45 | not given | not given | not given | 6.35 | 2.43 |
| 3 | 146.44 | not given | not given | not given | 5.18 | 3.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.594 | 1.2 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 15.652 | 4.41 | air | asphere |
| 3 | -46.287 | 1.2 | 1.49700 / 81.54 | element 2, asphere |
| 4 | -124.746 | 0.27 | air | asphere |
| 5 | 29.483 | 4.64 | 1.91082 / 35.25 | element 3 |
| 6 | -31.566 | 0.05 | air |  |
| 7 | 52.305 | 4.64 | 1.81600 / 46.62 | element 4 |
| 8 | -15.723 | 1 | 1.75211 / 25.05 | element 5 |
| 9 | 69.165 | 2.44 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -9.047 | 0.8 | 1.75520 / 27.51 | element 6 |
| 12 | -43.675 | 3.51 | 1.69680 / 55.53 | element 7 |
| 13 | -13.342 | 0.15 | air |  |
| 14 | 72.246 | 3.82 | 1.74320 / 49.34 | element 8, asphere |
| 15 | -15.821 | d15 | air | asphere |
| 16 | -53.355 | 1 | 1.59270 / 35.31 | element 9 |
| 17 | 2895.889 | 10.82 | air |  |
| 18 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 19 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.138 | -5.2882E-06 | -1.04148E-07 | 5.10478E-10 |
| 2 | 0.231 | 1.62988E-05 | 2.9543E-08 | 7.63951E-11 |
| 3 | 1.455 | -4.72083E-06 | 1.27902E-07 | -1.98702E-09 |
| 4 | 9.7 | -4.27125E-06 | -5.99103E-09 | -1.27825E-09 |
| 14 | 10.003 | -3.12715E-05 | -2.85032E-08 | 1.85689E-11 |
| 15 | -0.243 | 3.14567E-05 | -8.82386E-08 | 2.34814E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.31 | mm | 0.0692 | printed | Example 8 |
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
