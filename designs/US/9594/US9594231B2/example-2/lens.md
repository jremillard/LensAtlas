# Wide-angle camera lens with inner focusing, 11 elements, 19.41 mm, f/2.88 to 2.92

- lens: US9594231B2/example-2
- source: US9594231B2
- example: Example 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 19.41
- f_number: 2.88 to 2.92
- half_field_deg: 49.11 to 48.48
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens with inner focusing by Tamron from the patent "Inner focusing lens". It has
11 elements with 8 aspheric surfaces. The focal length is 19.41 mm at f/2.88 to 2.92, with a half
field of 49.11 to 48.48 degrees. One lens inside moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 19.41 | 2.88 | 49.11 | infinity | 1.48 | 6.626 |
| 2 | not given | 2.92 | 48.48 | 158 | 2.405 | 5.702 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.152 | 2 | 1.5935 / 67.00 |  |
| 2 | 16.214 | 6.369 | air |  |
| 3 | 31.366 | 1.5 | 1.497 / 81.61 |  |
| 4 | 13.499 | 5.658 | air |  |
| 5 | 51.837 | 1.3 | 1.592 / 67.02 | asphere |
| 6 | 13.285 | 2.866 | air | asphere |
| 7 | 27.62 | 2.238 | 1.881 / 40.14 |  |
| 8 | 87.188 | 12.69 | air |  |
| 9 | 23.272 | 1 | 1.881 / 40.14 |  |
| 10 | 13.324 | 5.334 | 1.4875 / 70.44 |  |
| 11 | -43.127 | 1.629 | air |  |
| 12 | infinity | 1.822 | air | stop |
| 13 | 30.203 | 4.424 | 1.4971 / 81.56 | asphere |
| 14 | -18.833 | d14 | air | asphere |
| 15 | 42.496 | 0.8 | 1.729 / 54.04 | asphere |
| 16 | 18.812 | d16 | air | asphere |
| 17 | 647.46 | 3.783 | 1.497 / 81.61 |  |
| 18 | -19.801 | 0.1 | air |  |
| 19 | -48.734 | 2.492 | 1.497 / 81.61 |  |
| 20 | -33.384 | 0.761 | air |  |
| 21 | -400 | 1.2 | 1.882 / 37.22 | asphere |
| 22 | 27.667 | 22.428 | air | asphere |
| 23 | infinity | 2.5 | 1.5168 / 64.20 | plane plate |
| 24 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.709E-05 | 2.6283E-07 | -1.4454E-09 | 4.3803E-12 |
| 6 | 0 | -6.1483E-05 | 4.0703E-08 | -1.1388E-09 | -6.015E-12 |
| 13 | 0 | -2.2964E-05 | -6.1034E-09 | -1.0258E-09 | 2.5147E-12 |
| 14 | 0 | 4.6889E-05 | -4.5934E-07 | 3.494E-09 | -1.7504E-11 |
| 15 | 0 | 2.0032E-05 | -1.058E-06 | 1.3913E-08 | -6.6138E-11 |
| 16 | 0 | 2.3359E-05 | -8.3928E-07 | 1.2186E-08 | -6.4391E-11 |
| 21 | 0 | -2.3499E-05 | -1.2412E-07 | 2.2965E-09 | -8.5091E-12 |
| 22 | 0 | -2.5375E-06 | -1.1587E-07 | 2.1605E-09 | -8.6835E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.41 | mm | 0.0776 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
