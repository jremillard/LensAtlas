# Telephoto lens, 11 elements, 112.109 mm, f/1.445

- lens: US9645353B2/table-5
- source: US9645353B2
- example: Table 5, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 112.109
- f_number: 1.445
- half_field_deg: 10.759
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Tamron from the patent "Optical system and image pickup apparatus". It has 11
elements with spherical surfaces only. The focal length is 112.109 mm at f/1.445, with a half field
of 10.759 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d6 | d17 |
|---|---|---|---|---|---|---|
| 1 | 112.109 | 1.445 | 10.759 | infinity | 19.053 | 2.068 |
| 2 | not given | not given | not given | 849.999 | 3.788 | 17.332 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.7439 | 5.737 | 1.95375 / 32.32 |  |
| 2 | 199.2286 | 0.5 | air |  |
| 3 | 51.1798 | 13.999 | 1.437 / 95.10 |  |
| 4 | 368.45 | 8.5 | air |  |
| 5 | 318.1258 | 1.8 | 1.62004 / 36.30 |  |
| 6 | 38.4465 | d6 | air |  |
| 7 | 42.7291 | 7.637 | 1.59282 / 68.62 |  |
| 8 | 147.5531 | 0.5 | air |  |
| 9 | 33.7593 | 10 | 1.437 / 95.10 |  |
| 10 | -1664.0285 | 1.5 | 1.6727 / 32.17 |  |
| 11 | 24.8668 | 9.275 | air |  |
| 12 | infinity | 5.963 | air | stop |
| 13 | -40.6766 | 3.314 | 1.8061 / 33.27 |  |
| 14 | 42.2856 | 7.871 | 1.95375 / 32.32 |  |
| 15 | -58.6609 | 0.5 | air |  |
| 16 | 110.2689 | 2.876 | 2.001 / 29.13 |  |
| 17 | -616.3326 | d17 | air |  |
| 18 | 388.062 | 1 | 1.60342 / 38.01 |  |
| 19 | 50.6042 | 3.894 | air |  |
| 20 | 91.1632 | 3.44 | 1.72916 / 54.67 |  |
| 21 | -262.1401 | 37.574 | air |  |
| 22 | infinity | 2 | 1.5168 / 64.20 | plane plate |
| 23 | infinity | 1 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 112.109 | mm | 0.448 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
