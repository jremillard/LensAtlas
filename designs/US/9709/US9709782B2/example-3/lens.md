# Camera lens, 9 elements, 35.5 mm, f/1.44

- lens: US9709782B2/example-3
- source: US9709782B2
- example: Example 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 35.5
- f_number: 1.44
- half_field_deg: 21.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta from the patent "Image-capturing optical system, image-capturing
optical apparatus and digital device". It has 9 elements with 4 aspheric surfaces. The focal length
is 35.5 mm at f/1.44, with a half field of 21.8 degrees. The groups behind the stop move for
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

| position | focal length | F-number | half field (deg) | object distance | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 35.5 | 1.44 | 21.8 | infinity | 6.35 | 15.25 |
| 2 | not given | not given | not given | 248 | 1 | 20.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.374 | 3.24 | 1.92286 / 20.88 |  |
| 2 | 37.384 | 0.8 | 1.54072 / 47.20 |  |
| 3 | 15.667 | 2.85 | air |  |
| 4 | 22.941 | 6.11 | 1.883 / 40.81 |  |
| 5 | -44.448 | 0.8 | 1.7552 / 27.53 |  |
| 6 | 20.326 | 3.38 | air |  |
| 7 | infinity | 4.73 | air | stop |
| 8 | -19.277 | 0.8 | 1.71736 / 29.50 |  |
| 9 | 26.038 | 7.14 | 1.883 / 40.81 |  |
| 10 | -24.705 | d10 | air |  |
| 11 | 22.002 | 3.69 | 1.8086 / 40.42 | asphere |
| 12 | 81.929 | 2.19 | air | asphere |
| 13 | 115.042 | 0.9 | 1.68893 / 31.16 |  |
| 14 | 23.39 | 7.52 | air |  |
| 15 | -201.941 | 3.92 | 1.7432 / 49.30 | asphere |
| 16 | -30.031 | d16 | air | asphere |
| 17 | infinity | 1.5 | 1.5168 / 64.20 | plane plate |
| 18 | infinity | 0.86 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 6.747E-06 | 9.75E-09 | 0 |
| 12 | 0 | 2.047E-05 | -1.855E-08 | 0 |
| 15 | 0 | -1.828E-05 | -8.421E-08 | -9.906E-10 |
| 16 | 0 | -6.233E-06 | -6.805E-08 | -6.513E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.5 | mm | 0.142 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
