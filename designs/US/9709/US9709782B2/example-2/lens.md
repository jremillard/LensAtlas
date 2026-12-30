# Camera lens, 9 elements, 34.4 mm, f/1.44

- lens: US9709782B2/example-2
- source: US9709782B2
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34.4
- f_number: 1.44
- half_field_deg: 22.35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta from the patent "Image-capturing optical system, image-capturing
optical apparatus and digital device". It has 9 elements with 4 aspheric surfaces. The focal length
is 34.4 mm at f/1.44, with a half field of 22.35 degrees. The groups behind the stop move for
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
| 1 | 34.4 | 1.44 | 22.35 | infinity | 5.99 | 14.3 |
| 2 | not given | not given | not given | 250 | 1 | 19.29 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 3.2 | 1.92286 / 20.88 |  |
| 2 | 35.652 | 0.8 | 1.54072 / 47.20 |  |
| 3 | 15.628 | 2.82 | air |  |
| 4 | 22.565 | 5.88 | 1.881 / 40.14 |  |
| 5 | -52.994 | 0.8 | 1.74077 / 27.76 |  |
| 6 | 20.116 | 3.29 | air |  |
| 7 | infinity | 4.56 | air | stop |
| 8 | -19.414 | 0.8 | 1.72825 / 28.32 |  |
| 9 | 25.366 | 7 | 1.881 / 40.14 |  |
| 10 | -24.59 | d10 | air |  |
| 11 | 19.873 | 4.43 | 1.8086 / 40.42 | asphere |
| 12 | 169.014 | 0.2 | air | asphere |
| 13 | 86.985 | 0.9 | 1.6727 / 32.17 |  |
| 14 | 18.59 | 8.94 | air |  |
| 15 | -56.772 | 3.77 | 1.7432 / 49.30 | asphere |
| 16 | -24.091 | d16 | air | asphere |
| 17 | infinity | 1.5 | 1.5168 / 64.20 | plane plate |
| 18 | infinity | 0.85 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 2.143E-06 | 1.112E-08 | 0 |
| 12 | 0 | 2.156E-05 | -2.258E-08 | 0 |
| 15 | 0 | -2.017E-05 | -7.711E-08 | -1.253E-09 |
| 16 | 0 | -4.56E-06 | -6.286E-08 | -7.531E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.4 | mm | 0.138 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
