# Camera lens, 9 elements, 36 mm, f/1.44

- lens: US9709782B2/example-7
- source: US9709782B2
- example: Example 7, in text.md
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
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 14.2.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 36 | 1.44 | 21.55 | infinity | 5.35 | 1 |
| 2 | not given | not given | not given | 245 | 1 | 5.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 3.9 | 1.92286 / 20.88 |  |
| 2 | 52.552 | 0.8 | 1.58144 / 40.89 |  |
| 3 | 14.862 | 3.08 | air |  |
| 4 | 23.099 | 6.33 | 1.881 / 40.14 |  |
| 5 | -35.353 | 0.8 | 1.80518 / 25.46 |  |
| 6 | 20.52 | 3.77 | air |  |
| 7 | infinity | 4.77 | air | stop |
| 8 | -19.571 | 0.8 | 1.72825 / 28.32 |  |
| 9 | 24.189 | 7.94 | 1.881 / 40.14 |  |
| 10 | -23.952 | d10 | air |  |
| 11 | 19.226 | 3.57 | 1.8086 / 40.42 | asphere |
| 12 | 24.467 | 11.31 | air | asphere |
| 13 | -141.247 | 3.67 | 1.7432 / 49.30 | asphere |
| 14 | -29.627 | d14 | air | asphere |
| 15 | 691.825 | 0.8 | 1.84666 / 23.78 |  |
| 16 | 126 | 14.82 | air |  |
| 17 | infinity | 1.5 | 1.5168 / 64.20 | plane plate |
| 18 | infinity | 0.8 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 1.73E-05 | -2.279E-08 | 7.164E-10 |
| 12 | 0 | 3.623E-05 | -4.5E-08 | 1.46E-09 |
| 13 | 0 | -2.391E-05 | -2.384E-07 | 1.462E-10 |
| 14 | 0 | -6.439E-06 | -1.917E-07 | 1.485E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
