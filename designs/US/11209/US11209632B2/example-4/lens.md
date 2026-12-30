# Projection lens, 7 elements, 32.3 mm, f/2.2

- lens: US11209632B2/example-4
- source: US11209632B2
- example: Example 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 32.3
- f_number: 2.2
- half_field_deg: 11.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Ricoh from the patent "Projection optical system and image projection device".
It has 7 elements with spherical surfaces only. The focal length is 32.3 mm at f/2.2, with a half
field of 11.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 303 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -286.53 | 4.9 | 1.51633 / 64.14 |  |
| 2 | -45.705 | 0.5 | air |  |
| 3 | 19.15 | 4.6 | 1.717 / 47.93 |  |
| 4 | 136.16 | 1.48 | air |  |
| 5 | -210 | 5.16 | 1.57501 / 41.51 |  |
| 6 | 9.225 | 3.81 | air |  |
| 7 | infinity | 2.23 | air | stop |
| 8 | -11.9 | 8.24 | 1.8061 / 40.93 |  |
| 9 | -17.92 | 3.56 | air |  |
| 10 | 30.15 | 5.82 | 1.497 / 81.55 |  |
| 11 | -30.15 | 0.79 | air |  |
| 12 | 33.64 | 2.45 | 1.71736 / 29.52 |  |
| 13 | 15.799 | 4.48 | air |  |
| 14 | 23.414 | 11 | 1.497 / 81.55 |  |
| 15 | -34.36 | 1.48 | air |  |
| 16 | infinity | 20 | 1.58913 / 61.14 | plane plate |
| 17 | infinity | 6 | air |  |
| 18 | infinity | 1.1 | 1.51823 / 58.90 | plane plate |
| 19 | infinity | 3.95 | air |  |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.3 | mm | 0.129 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
