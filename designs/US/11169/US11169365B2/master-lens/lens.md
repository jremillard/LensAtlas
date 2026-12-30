# Short telephoto lens, 14 elements, 100 mm, f/2

- lens: US11169365B2/master-lens
- source: US11169365B2
- example: Numerical example of the master lens, table 1 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 95.86 to 100.15
- f_number: 2 to 2.8
- half_field_deg: 12.19 to 12.72
- wavelength_um: 0.5876
- reading: AI

## Description

A short telephoto lens by Canon for a camera with an exchangeable lens. It is the lens in front of
the eight rear converters of this patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d10 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 100.15 | 2 | 12.19 | infinity | 4.027 | 14.157 | 13.248 | 1 | 35 |
| 2 | 100.04 | 2 | 12.2 | 4845.07 | 4.327 | 13.856 | 12.78 | 1.467 | 35 |
| 3 | 95.86 | 2.8 | 12.72 | 231.23 | 15.154 | 3.03 | 2.905 | 11.343 | 35.376 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.7804 | 7 | 1.76385 / 48.49 |  |
| 2 | -430.998 | 0.5 | air |  |
| 3 | 48.3018 | 9.6 | 1.53775 / 74.70 |  |
| 4 | -136.5166 | 1.8 | 1.85478 / 24.80 |  |
| 5 | 141.731 | d5 | air |  |
| 6 | 342.7978 | 5 | 1.89286 / 20.36 |  |
| 7 | -104.6205 | 1.5 | 1.51633 / 64.14 |  |
| 8 | 30.4224 | 6 | air |  |
| 9 | -125.4496 | 1.5 | 1.59551 / 39.24 |  |
| 10 | 91.3223 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | infinity | 4 | 1.91082 / 35.25 |  |
| 13 | -92.1494 | 2.35 | air |  |
| 14 | -39.9735 | 2.5 | 1.72825 / 28.46 |  |
| 15 | -85.4438 | d15 | air |  |
| 16 | 184.1552 | 4.6 | 1.76385 / 48.49 |  |
| 17 | -68.076 | 0.5 | air |  |
| 18 | 44.443 | 7.4 | 1.53775 / 74.70 |  |
| 19 | -57.1397 | 1.5 | 1.80518 / 25.42 |  |
| 20 | -159.1922 | d20 | air |  |
| 21 | 301.3443 | 1.5 | 1.67300 / 38.15 |  |
| 22 | 31.5275 | 18.2616 | air |  |
| 23 | -30.8186 | 1.5 | 1.51742 / 52.43 |  |
| 24 | -130.0211 | 0.5 | air |  |
| 25 | 1275.4399 | 6.5 | 1.91082 / 35.25 |  |
| 26 | -49.83 | d26 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100.15 | mm | 0.401 | printed | table of the master lens |
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 5 | position 1 | 70.9504 | mm | 0.284 | printed | table of the master lens |
| fg2 | focal length of lens group 2 of the patent, surfaces 6 to 10 | position 1 | -44.4358 | mm | 0.178 | printed | table of the master lens |
| fg3 | focal length of lens group 3 of the patent, surfaces 11 to 15 | position 1 | 1954.0227 | mm | 7.82 | printed | table of the master lens |
| fg4 | focal length of lens group 4 of the patent, surfaces 16 to 20 | position 1 | 36.566 | mm | 0.146 | printed | table of the master lens |
| fg5 | focal length of lens group 5 of the patent, surfaces 21 to 26 | position 1 | -137.5262 | mm | 0.55 | printed | table of the master lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surface between the stop and surface 13 is printed with a radius of -4e+010 mm, which is a
  plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
