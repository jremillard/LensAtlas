# Camera lens with inner focusing, 34.4 mm, f/1.44

- lens: US9411139B2/example-2
- source: US9411139B2
- example: Example 2, in text.md
- type: camera lens, prime
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34.4 to None
- f_number: 1.44 to None
- half_field_deg: 22.45 to None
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | infinity | 34.4 | 1.44 | 22.45 | 2.25 | 7.88 |
| 2 | 245 | not given | not given | not given | 8.63 | 1.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.035 | 1 | 1.51680 / 64.20 | element 1 |
| 2 | 18.037 | 7.03 | 1.91082 / 35.25 | element 2 |
| 3 | 289.461 | 0.4 | air |  |
| 4 | 49.969 | 0.9 | 1.80860 / 40.42 | element 3, asphere |
| 5 | 15.572 | 7.51 | air | asphere |
| 6 | -21.693 | 0.9 | 1.76182 / 26.61 | element 4 |
| 7 | 20.865 | 7.44 | 1.80420 / 46.50 | element 5 |
| 8 | -28.95 | 0.2 | air |  |
| 9 | 39.069 | 4.96 | 1.72916 / 54.67 | element 6 |
| 10 | -56.417 | 0.51 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -81.647 | 0.9 | 1.58144 / 40.89 | element 7 |
| 13 | 22.943 | 3.34 | air |  |
| 14 | 366.772 | 2.5 | 1.84666 / 23.78 | element 8 |
| 15 | -72.811 | d15 | air |  |
| 16 | 37.714 | 5.44 | 1.74320 / 49.30 | element 9, asphere |
| 17 | -28.132 | 2.64 | air | asphere |
| 18 | -83.441 | 0.9 | 1.71736 / 29.50 | element 10 |
| 19 | 33.234 | 16 | air |  |
| 20 | infinity | 1.5 | 1.52249 / 59.48 | filter |
| 21 | infinity | 0.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.107E-05 | -2.926E-08 | 5.105E-12 |
| 5 | 0 | 9.68E-06 | 1.808E-08 | 3.056E-10 |
| 16 | 0 | -2.298E-06 | -1.424E-09 | 2.159E-11 |
| 17 | 0 | 1.545E-05 | -1.461E-08 | 4.199E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.4 | mm | 0.138 | printed | Example 2 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.81 | mm | 0.0052 | printed | the last thickness of the table |
| bf_2 | paraxial image distance from the last surface | position 2 | 0.81 | mm | 0.12 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the free diameter of the stop: 11.783 mm.
- For the near object the image lies up to 0.3 mm behind the printed place. The patent does not tell
  from which point it measures the object distance; the table counts it from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
