# Projection lens, 7 elements, 30.6 mm, f/2.2

- lens: US11209632B2/example-8
- source: US11209632B2
- example: Example 8, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.6
- f_number: 2.2
- half_field_deg: 11
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Ricoh from the patent "Projection optical system and image projection device".
It has 7 elements with spherical surfaces only. The focal length is 30.6 mm at f/2.2, with a half
field of 11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 303 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.538 | 2.38 | 1.51633 / 64.14 |  |
| 2 | -27.623 | 0.3 | air |  |
| 3 | 20.35 | 4.79 | 1.717 / 47.93 |  |
| 4 | -183 | 0.85 | air |  |
| 5 | -46.369 | 3.8 | 1.57501 / 41.51 |  |
| 6 | 10.518 | 4.4 | air |  |
| 7 | -11.419 | 8.38 | 1.8061 / 40.93 |  |
| 8 | -17.099 | 0.3 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 24.688 | 6.16 | 1.497 / 81.55 |  |
| 11 | -40.37 | 4.55 | air |  |
| 12 | 38.55 | 3.4 | 1.71736 / 29.52 |  |
| 13 | 16.161 | 0.65 | air |  |
| 14 | 20.43 | 7.58 | 1.497 / 81.55 |  |
| 15 | -42.04 | 1.47 | air |  |
| 16 | infinity | 20 | 1.58913 / 61.14 | plane plate |
| 17 | infinity | 6 | air |  |
| 18 | infinity | 1.1 | 1.51823 / 58.90 | plane plate |
| 19 | infinity | 3.95 | air |  |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.6 | mm | 0.122 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
