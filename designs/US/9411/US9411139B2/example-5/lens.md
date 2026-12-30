# Camera lens with inner focusing, 34.4 mm, f/1.44

- lens: US9411139B2/example-5
- source: US9411139B2
- example: Example 5, in text.md
- type: camera lens, prime
- elements: 10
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
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | infinity | 34.4 | 1.44 | 22.4 | 2.25 | 9.34 |
| 2 | 228 | not given | not given | not given | 5.85 | 5.74 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.048 | 1 | 1.67270 / 32.17 | element 1 |
| 2 | 23.068 | 6.48 | air |  |
| 3 | 26.807 | 6.93 | 1.90200 / 25.10 | element 2 |
| 4 | -287.27 | 2.48 | air |  |
| 5 | 37.063 | 1 | 1.80860 / 40.42 | element 3, asphere |
| 6 | 21.783 | 6.7 | air | asphere |
| 7 | -38.746 | 0.9 | 1.80518 / 25.46 | element 4 |
| 8 | 19.3 | 9 | 1.72916 / 54.67 | element 5 |
| 9 | -38.716 | 0.2 | air |  |
| 10 | 41.882 | 5.94 | 1.72916 / 54.67 | element 6 |
| 11 | -45.882 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 118.583 | 0.9 | 1.56384 / 60.83 | element 7 |
| 14 | 17.072 | d14 | air |  |
| 15 | 544.243 | 0.8 | 1.64769 / 33.84 | element 8 |
| 16 | 15.606 | 7.56 | 1.88300 / 40.80 | element 9 |
| 17 | -44.593 | 5.23 | air |  |
| 18 | -13.46 | 1.2 | 1.58313 / 59.38 | element 10, asphere |
| 19 | -21.466 | 13.3 | air | asphere |
| 20 | infinity | 1.5 | 1.52249 / 59.48 | filter |
| 21 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.936E-06 | -1.521E-07 | 3.247E-10 | -2.328E-13 |
| 6 | 0 | 1.236E-05 | -1.346E-07 | 2.68E-10 | -3.05E-13 |
| 18 | 0 | 3.534E-04 | -2.871E-06 | 1.786E-08 | -4.286E-11 |
| 19 | 0 | 3.07E-04 | -2.67E-06 | 1.532E-08 | -3.756E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.4 | mm | 0.138 | printed | Example 5 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.8 | mm | 0.018 | printed | the last thickness of the table |
| bf_2 | paraxial image distance from the last surface | position 2 | 0.8 | mm | 0.36 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the free diameter of the stop: 12.507 mm.
- For the near object the image lies up to 0.3 mm behind the printed place. The patent does not tell
  from which point it measures the object distance; the table counts it from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
