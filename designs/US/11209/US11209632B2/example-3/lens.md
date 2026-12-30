# Projection lens, 7 elements, 30.3 mm, f/2.2

- lens: US11209632B2/example-3
- source: US11209632B2
- example: Example 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.3
- f_number: 2.2
- half_field_deg: 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Ricoh from the patent "Projection optical system and image projection device".
It has 7 elements with spherical surfaces only. The focal length is 30.3 mm at f/2.2, with a half
field of 11.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 303 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2027 | 5 | 1.651 / 56.16 |  |
| 2 | -47.351 | 0.7 | air |  |
| 3 | 19.491 | 4.72 | 1.717 / 47.93 |  |
| 4 | 196.54 | 1.33 | air |  |
| 5 | -79.515 | 7.58 | 1.70154 / 41.24 |  |
| 6 | 9.101 | 2.74 | air |  |
| 7 | infinity | 1.8 | air | stop |
| 8 | -13.63 | 6.84 | 1.804 / 39.59 |  |
| 9 | -20.509 | 1.45 | air |  |
| 10 | 28.4 | 5 | 1.59522 / 67.74 |  |
| 11 | -28.4 | 0.3 | air |  |
| 12 | 49.136 | 0.9 | 1.71736 / 29.52 |  |
| 13 | 16.381 | 1.68 | air |  |
| 14 | 24.371 | 8.06 | 1.59522 / 67.74 |  |
| 15 | -28.474 | 1.39 | air |  |
| 16 | infinity | 20 | 1.58913 / 61.14 | plane plate |
| 17 | infinity | 6 | air |  |
| 18 | infinity | 1.1 | 1.51823 / 58.90 | plane plate |
| 19 | infinity | 3.95 | air |  |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.3 | mm | 0.121 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
