# Camera lens, 9 elements, 36 mm, f/1.44

- lens: US9709782B2/example-1
- source: US9709782B2
- example: Example 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 36
- f_number: 1.44
- half_field_deg: 21.55
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta from the patent "Image-capturing optical system, image-capturing
optical apparatus and digital device". It has 9 elements with 4 aspheric surfaces. The focal length
is 36 mm at f/1.44, with a half field of 21.55 degrees. The groups behind the stop move for
focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 14.2.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36 | 1.44 | 21.55 | infinity | 6.56 | 15.25 |
| 2 | not given | not given | not given | 248 | 1 | 20.81 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.023 | 3.1 | 1.92286 / 20.88 |  |
| 2 | 36.965 | 0.1 | air |  |
| 3 | 25.381 | 0.8 | 1.58144 / 40.89 |  |
| 4 | 15.107 | 2.76 | air |  |
| 5 | 20.875 | 6.21 | 1.881 / 40.14 |  |
| 6 | -61.734 | 0.8 | 1.74077 / 27.76 |  |
| 7 | 16.304 | 3.87 | air |  |
| 8 | infinity | 4.6 | air | stop |
| 9 | -18.904 | 0.8 | 1.71736 / 29.50 |  |
| 10 | 22.994 | 7.41 | 1.881 / 40.14 |  |
| 11 | -24.058 | d11 | air |  |
| 12 | 20.818 | 4.23 | 1.8086 / 40.42 | asphere |
| 13 | 36.325 | 4.13 | air | asphere |
| 14 | -326.087 | 0.9 | 1.71736 / 29.50 |  |
| 15 | 39.492 | 3.71 | air |  |
| 16 | -1898.2 | 4.48 | 1.7432 / 49.30 | asphere |
| 17 | -26.391 | d17 | air | asphere |
| 18 | infinity | 1.5 | 1.5168 / 64.20 | plane plate |
| 19 | infinity | 0.85 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 2.451E-05 | -1.274E-08 | 8.825E-10 | 0 |
| 13 | 0 | 5.117E-05 | -4.816E-08 | 1.826E-09 | 0 |
| 16 | 0 | -1.142E-05 | -2.72E-07 | 1.129E-09 | -6.579E-12 |
| 17 | 0 | 4.65E-07 | -2.263E-07 | 9.904E-10 | -5.779E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
