# Camera lens, 9 elements, 34.4 mm, f/1.44

- lens: US9709782B2/example-5
- source: US9709782B2
- example: Example 5, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34.4
- f_number: 1.44
- half_field_deg: 22.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta from the patent "Image-capturing optical system, image-capturing
optical apparatus and digital device". It has 9 elements with 3 aspheric surfaces. The focal length
is 34.4 mm at f/1.44, with a half field of 22.45 degrees. The groups behind the stop move for
focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 14.2.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d10 | d15 |
|---|---|---|---|---|---|---|
| 1 | 34.4 | 1.44 | 22.45 | infinity | 6.08 | 15.25 |
| 2 | not given | not given | not given | 248 | 1 | 20.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 3.42 | 1.92286 / 20.88 |  |
| 2 | 38.852 | 0.8 | 1.54072 / 47.20 |  |
| 3 | 14.821 | 3.23 | air |  |
| 4 | 23.135 | 6.09 | 1.881 / 40.14 |  |
| 5 | -41.117 | 0.8 | 1.7552 / 27.53 |  |
| 6 | 20.433 | 3.22 | air |  |
| 7 | infinity | 4.57 | air | stop |
| 8 | -19.457 | 0.8 | 1.72825 / 28.32 |  |
| 9 | 24.147 | 7.32 | 1.881 / 40.14 |  |
| 10 | -23.734 | d10 | air |  |
| 11 | 19.159 | 6.46 | 1.72916 / 54.67 |  |
| 12 | -97.807 | 1 | 1.7432 / 49.30 |  |
| 13 | 21.886 | 6.81 | air | asphere |
| 14 | -54.685 | 3.84 | 1.7432 / 49.30 | asphere |
| 15 | -23.41 | d15 | air | asphere |
| 16 | infinity | 1.5 | 1.5168 / 64.20 | plane plate |
| 17 | infinity | 0.86 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 1.815E-05 | -1.089E-08 | 0 | 0 |
| 14 | 0 | -4.464E-05 | -6.933E-07 | 4.553E-09 | -4.799E-11 |
| 15 | 0 | -2.129E-05 | -4.329E-07 | 2.071E-09 | -1.828E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.4 | mm | 0.138 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
