# Short telephoto lens with 2x rear converter, 23 elements, 200.17 mm, f/4

- lens: US11169365B2/example-4
- source: US11169365B2
- example: Numerical Example 4, tables 1 and 5 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200.17
- f_number: 4.0
- half_field_deg: 6.17
- wavelength_um: 0.5876
- reading: AI

## Description

A 100 mm lens by Canon with a rear converter that makes the focal length 2 times longer. The
converter (nine lenses) starts at surface 27.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- F-number 4.0 (focal length divided by entrance pupil diameter).
- Half field: 6.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.7804 | 7 | 1.76385 / 48.49 |  |
| 2 | -430.998 | 0.5 | air |  |
| 3 | 48.3018 | 9.6 | 1.53775 / 74.70 |  |
| 4 | -136.5166 | 1.8 | 1.85478 / 24.80 |  |
| 5 | 141.731 | 4.0272 | air |  |
| 6 | 342.7978 | 5 | 1.89286 / 20.36 |  |
| 7 | -104.6205 | 1.5 | 1.51633 / 64.14 |  |
| 8 | 30.4224 | 6 | air |  |
| 9 | -125.4496 | 1.5 | 1.59551 / 39.24 |  |
| 10 | 91.3223 | 14.1566 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | infinity | 4 | 1.91082 / 35.25 |  |
| 13 | -92.1494 | 2.35 | air |  |
| 14 | -39.9735 | 2.5 | 1.72825 / 28.46 |  |
| 15 | -85.4438 | 13.2476 | air |  |
| 16 | 184.1552 | 4.6 | 1.76385 / 48.49 |  |
| 17 | -68.076 | 0.5 | air |  |
| 18 | 44.443 | 7.4 | 1.53775 / 74.70 |  |
| 19 | -57.1397 | 1.5 | 1.80518 / 25.42 |  |
| 20 | -159.1922 | 1 | air |  |
| 21 | 301.3443 | 1.5 | 1.67300 / 38.15 |  |
| 22 | 31.5275 | 18.2616 | air |  |
| 23 | -30.8186 | 1.5 | 1.51742 / 52.43 |  |
| 24 | -130.0211 | 0.5 | air |  |
| 25 | 1275.4399 | 6.5 | 1.91082 / 35.25 |  |
| 26 | -49.83 | 4 | air |  |
| 27 | 61.7715 | 3.15 | 1.85478 / 24.80 |  |
| 28 | -848.144 | 2.5 | air |  |
| 29 | 96.5357 | 1 | 1.88300 / 40.76 |  |
| 30 | 16.3502 | 0.95 | air |  |
| 31 | 18 | 8.8 | 1.67270 / 32.10 |  |
| 32 | -21.6503 | 1 | 1.95375 / 32.32 |  |
| 33 | 65.0179 | 2.5 | air |  |
| 34 | -71.2082 | 1 | 1.88300 / 40.76 |  |
| 35 | 28.348 | 11 | 1.59551 / 39.24 |  |
| 36 | -20 | 1.5 | 1.95375 / 32.32 |  |
| 37 | 423.668 | 1.2 | air |  |
| 38 | 1073.8356 | 9.8 | 1.53172 / 48.84 |  |
| 39 | -26.6847 | 0.2 | air |  |
| 40 | -96.2909 | 11 | 1.51633 / 64.14 |  |
| 41 | -27.9384 | 10.6865 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200.17 | mm | 0.801 | printed | Numerical Example 4, tables 1 and 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints only the converter. It starts 4 mm behind the last surface of the master lens:
  the table gives 31 mm from the image plane of the master lens, whose image lies 35 mm behind it.
- The surface between the stop and surface 13 is printed with a radius of -4e+010 mm, which is a
  plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
