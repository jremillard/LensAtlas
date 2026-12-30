# Camera lens with inner focusing, 16 mm, f/1.72

- lens: US8947793B2/example-2
- source: US8947793B2
- example: Example 2, in text.md
- type: camera lens, prime
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16 to None
- f_number: 1.72 to None
- half_field_deg: 36.58 to None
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
| 1 | infinity | 16 | 1.72 | 36.58 | 2 | 4.59 |
| 2 | 479.83 | not given | not given | not given | 2.83 | 3.76 |
| 3 | 139.44 | not given | not given | not given | 4.74 | 1.85 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.644 | 1 | 1.60300 / 65.44 | element 1 |
| 2 | 12.026 | 2.12 | air |  |
| 3 | 30.305 | 1.2 | 1.68893 / 31.08 | element 2, asphere |
| 4 | 17.732 | 4.99 | air | asphere |
| 5 | 17.328 | 2.69 | 1.92286 / 20.88 | element 3 |
| 6 | 59.102 | 1 | 1.58144 / 40.75 | element 4 |
| 7 | 29.113 | 5.04 | air |  |
| 8 | infinity | 3.51 | air | stop |
| 9 | -11.676 | 1 | 1.92286 / 20.88 | element 5 |
| 10 | 85.427 | 3.91 | 1.83481 / 42.71 | element 6 |
| 11 | -16.784 | 0.1 | air |  |
| 12 | 36.189 | 3.92 | 1.80610 / 40.92 | element 7, asphere |
| 13 | -22.804 | d13 | air | asphere |
| 14 | 44.009 | 1 | 1.68893 / 31.07 | element 8 |
| 15 | 17.291 | d15 | air |  |
| 16 | 28.209 | 4.95 | 1.80610 / 40.92 | element 9, asphere |
| 17 | -40.225 | 0.1 | air | asphere |
| 18 | -268.143 | 1 | 1.59270 / 35.31 | element 10 |
| 19 | 36.68 | 10.62 | air |  |
| 20 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 21 | infinity | 1.74 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 7.554 | 2.07444E-04 | -1.67966E-06 | -6.42096E-09 | 2.19295E-10 | -1.74479E-12 |
| 4 | -1.325 | 2.82036E-04 | -1.24246E-06 | -1.91341E-08 | 4.35944E-10 | -3.35543E-12 |
| 12 | 0 | -3.54666E-05 | 5.70299E-07 | -6.52032E-09 | 2.52235E-11 | 0 |
| 13 | 0 | 1.19746E-05 | 4.42517E-07 | -5.27387E-09 | 1.86903E-11 | 0 |
| 16 | 0 | 2.31959E-05 | 8.72773E-08 | 4.98712E-10 | -2.2579E-11 | 8.32884E-14 |
| 17 | 0 | 4.02466E-05 | -1.35944E-07 | 3.42392E-09 | -4.8278E-11 | 1.65637E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | Example 2 |
| bf_1 | paraxial image distance from the last surface | position 1 | 1.74 | mm | 0.014 | printed | the last thickness of the table |
| bf_3 | paraxial image distance from the last surface | position 3 | 1.74 | mm | 0.014 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is printed as "Magnification is -1/10", without an object distance. The object distance
  is calculated so that the image stays in its place. The magnification is then about -1/30, so the
  printed value seems to be a misprint.
- Position 3 is printed as 200 mm from object to image. The object distance is this minus the length
  of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
