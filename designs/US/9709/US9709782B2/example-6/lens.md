# Camera lens, 9 elements, 34.4 mm, f/1.44

- lens: US9709782B2/example-6
- source: US9709782B2
- example: Example 6, in text.md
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
optical apparatus and digital device". It has 9 elements with 2 aspheric surfaces. The focal length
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
| 1 | 34.4 | 1.44 | 22.45 | infinity | 5.78 | 15.25 |
| 2 | not given | not given | not given | 248 | 1 | 20.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.514 | 4.05 | 1.92286 / 20.88 |  |
| 2 | 90.716 | 0.8 | 1.54072 / 47.20 |  |
| 3 | 15.067 | 2.82 | air |  |
| 4 | 22.457 | 6.3 | 1.881 / 40.14 |  |
| 5 | -29.085 | 0.8 | 1.78472 / 25.72 |  |
| 6 | 20.699 | 3.1 | air |  |
| 7 | infinity | 4.47 | air | stop |
| 8 | -19.656 | 0.8 | 1.72825 / 28.32 |  |
| 9 | 21.234 | 7.22 | 1.881 / 40.14 |  |
| 10 | -26.614 | d10 | air |  |
| 11 | 23.808 | 4.09 | 1.881 / 40.14 |  |
| 12 | 132.604 | 1 | 1.64769 / 33.84 |  |
| 13 | 26.086 | 9.92 | air |  |
| 14 | -204.92 | 3.29 | 1.8086 / 40.42 | asphere |
| 15 | -36.502 | d15 | air | asphere |
| 16 | infinity | 1.5 | 1.5168 / 64.20 | plane plate |
| 17 | infinity | 0.84 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -6.743E-05 | -4.001E-07 | 2.6E-10 | -1.365E-11 |
| 15 | 0 | -4.356E-05 | -3.231E-07 | 5.196E-10 | -6.835E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.4 | mm | 0.138 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
