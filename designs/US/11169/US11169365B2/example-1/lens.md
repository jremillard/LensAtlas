# Short telephoto lens with 1.4x rear converter, 20 elements, 140.08 mm, f/4

- lens: US11169365B2/example-1
- source: US11169365B2
- example: Numerical Example 1, tables 1 and 2 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 140.08
- f_number: 4.0
- half_field_deg: 8.78
- wavelength_um: 0.5876
- reading: AI

## Description

A 100 mm lens by Canon with a rear converter that makes the focal length 1.4 times longer. The
converter (six lenses) starts at surface 27.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- F-number 4.0 (focal length divided by entrance pupil diameter).
- Half field: 8.78 degrees.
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
| 26 | -49.83 | 2 | air |  |
| 27 | 232.6593 | 4.5 | 1.68893 / 31.07 |  |
| 28 | -51.6795 | 4.15 | air |  |
| 29 | -37.9548 | 1.2 | 1.80400 / 46.53 |  |
| 30 | 26.1818 | 6.6 | 1.65412 / 39.68 |  |
| 31 | 579.4296 | 5.6 | air |  |
| 32 | -32.2186 | 1.2 | 1.95375 / 32.32 |  |
| 33 | -590.9164 | 0.3 | air |  |
| 34 | 338.0844 | 9.4 | 1.51742 / 52.43 |  |
| 35 | -32.9619 | 0.3 | air |  |
| 36 | -211.2193 | 7.65 | 1.51633 / 64.14 |  |
| 37 | -38.7354 | 12.2814 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.08 | mm | 0.56 | printed | Numerical Example 1, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The converter starts 2 mm behind the last surface of the master lens: the table gives 35 mm and
  then 33 mm backwards.
- The surface between the stop and surface 13 is printed with a radius of -4e+010 mm, which is a
  plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
