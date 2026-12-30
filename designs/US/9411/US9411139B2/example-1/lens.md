# Camera lens with inner focusing, 34.4 mm, f/1.44

- lens: US9411139B2/example-1
- source: US9411139B2
- example: Example 1, in text.md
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
| 1 | infinity | 34.4 | 1.44 | 22.45 | 2.25 | 9.59 |
| 2 | 245 | not given | not given | not given | 10.34 | 1.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.206 | 1 | 1.51680 / 64.20 | element 1 |
| 2 | 19.951 | 6.92 | 1.88100 / 40.14 | element 2 |
| 3 | 524.854 | 1.24 | air |  |
| 4 | 64.086 | 0.9 | 1.80860 / 40.42 | element 3, asphere |
| 5 | 18.021 | 7.39 | air | asphere |
| 6 | -19.918 | 0.9 | 1.74077 / 27.76 | element 4 |
| 7 | 24.649 | 7.81 | 1.83481 / 42.72 | element 5 |
| 8 | -25.959 | 0.2 | air |  |
| 9 | 42.12 | 4.32 | 1.72916 / 54.68 | element 6 |
| 10 | -96.65 | 0.5 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -81.281 | 0.9 | 1.61293 / 36.96 | element 7 |
| 13 | 27.326 | 3.07 | air |  |
| 14 | 290.281 | 2.69 | 1.84666 / 23.78 | element 8 |
| 15 | -70.508 | d15 | air |  |
| 16 | 35.875 | 6.03 | 1.74320 / 49.30 | element 9, asphere |
| 17 | -31.635 | 3.2 | air | asphere |
| 18 | -136.084 | 0.9 | 1.84666 / 23.88 | element 10 |
| 19 | 35.443 | 15.89 | air |  |
| 20 | infinity | 1.5 | 1.51680 / 64.20 | filter |
| 21 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.021E-06 | -5.308E-08 | 1.363E-10 | -4.192E-13 |
| 5 | 0 | 1.432E-05 | -3.053E-09 | 3.58E-10 | -3.205E-13 |
| 16 | 0 | -2.145E-06 | -5.956E-09 | 5.079E-11 | 0 |
| 17 | 0 | 1.364E-05 | -1.582E-08 | 6.274E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.4 | mm | 0.138 | printed | Example 1 |
| bf_1 | paraxial image distance from the last surface | position 1 | 0.8 | mm | 0.0042 | printed | the last thickness of the table |
| bf_2 | paraxial image distance from the last surface | position 2 | 0.8 | mm | 0.17 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the free diameter of the stop: 12.203 mm.
- For the near object the image lies up to 0.3 mm behind the printed place. The patent does not tell
  from which point it measures the object distance; the table counts it from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
