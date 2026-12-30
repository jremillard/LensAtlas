# Short telephoto lens with 1.4x rear converter, 20 elements, 139.8 mm, f/2.8

- lens: US11169365B2/example-2
- source: US11169365B2
- example: Numerical Example 2, tables 1 and 3 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 139.8
- f_number: 2.8
- half_field_deg: 8.8
- wavelength_um: 0.5876
- reading: AI

## Description

A 100 mm lens by Canon with a rear converter that makes the focal length 1.4 times longer. The
converter (six lenses) starts at surface 27.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 8.8 degrees.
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
| 26 | -49.83 | 1 | air |  |
| 27 | 115.9877 | 3.6 | 1.68948 / 31.02 |  |
| 28 | -160.8553 | 3.65 | air | asphere |
| 29 | -129.2898 | 1 | 1.88300 / 40.80 |  |
| 30 | 22.9193 | 7.7 | 1.68893 / 31.07 |  |
| 31 | -325.2307 | 8 | air |  |
| 32 | -23.4773 | 1.2 | 2.00100 / 29.13 |  |
| 33 | -112.2037 | 2.3 | air |  |
| 34 | -118.3406 | 8.4 | 1.48749 / 70.24 |  |
| 35 | -29.0088 | 0.2 | air |  |
| 36 | -124.129 | 6.6 | 1.88300 / 40.80 |  |
| 37 | -43.069 | 10.7705 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | 0 | -2.16358E-06 | 1.24978E-09 | -9.69077E-12 | 2.00404E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 139.8 | mm | 0.559 | printed | Numerical Example 2, tables 1 and 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints only the converter. It starts 1 mm behind the last surface of the master lens:
  the table gives 34 mm from the image plane of the master lens, whose image lies 35 mm behind it.
- The surface between the stop and surface 13 is printed with a radius of -4e+010 mm, which is a
  plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
