# Camera lens with inner focusing, 17.24 mm, f/1.72

- lens: US8654448B2/example-6
- source: US8654448B2
- example: Example 6, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.24 to None
- f_number: 1.72 to None
- half_field_deg: 34.635 to None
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
| 1 | infinity | 17.24 | 1.72 | 34.635 | 8.55 | 1.93 |
| 2 | 505.91 | not given | not given | not given | 8 | 2.48 |
| 3 | 145.71 | not given | not given | not given | 6.73 | 3.74 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 672.761 | 1.2 | 1.58313 / 59.38 | element 1 |
| 2 | 13.584 | 3.15 | air | asphere |
| 3 | 51.861 | 1.2 | 1.49700 / 81.54 | element 2 |
| 4 | 16.899 | 0.17 | air |  |
| 5 | 14.589 | 5.71 | 1.81600 / 46.62 | element 3 |
| 6 | -27.642 | 1 | 1.59270 / 35.31 | element 4 |
| 7 | -126.683 | 1.27 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -8.333 | 0.8 | 1.75520 / 27.51 | element 5 |
| 10 | -340.07 | 3.71 | 1.72916 / 54.68 | element 6 |
| 11 | -13.125 | 0.2 | air |  |
| 12 | 57.837 | 4.98 | 1.69350 / 53.21 | element 7, asphere |
| 13 | -14.919 | d13 | air | asphere |
| 14 | 41.929 | 1 | 1.59270 / 35.31 | element 8 |
| 15 | 21.742 | 0.15 | air |  |
| 16 | 17.103 | 1.89 | 1.69350 / 53.21 | element 9, asphere |
| 17 | 20.246 | 12.56 | air | asphere |
| 18 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 19 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.083 | 1.18566E-05 | -4.05288E-08 | 1.49099E-09 |
| 12 | 7.009 | -5.9325E-06 | -1.84305E-07 | 5.78519E-10 |
| 13 | -1.026 | 2.29476E-05 | -1.32281E-07 | 8.15241E-11 |
| 16 | 0.345 | -1.35924E-04 | 2.90102E-07 | 1.13155E-09 |
| 17 | -3.09 | -1.11559E-04 | 5.29638E-07 | 1.00115E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.24 | mm | 0.069 | printed | Example 6 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.75 | mm | 0.003 | printed | the last thickness of the table |
| bf_3 | paraxial image distance from the last surface | position 3 | 0.75 | mm | 0.0039 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is printed as "Magnification is -1/10", without an object distance. The object distance
  is calculated so that the image stays in its place. The magnification is then about -1/30, so the
  printed value seems to be a misprint.
- Position 3 is printed as 200 mm from object to image. The object distance is 200 mm minus the
  length of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
