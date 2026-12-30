# Projection lens, 6 elements, 31.3 mm, f/2.2

- lens: US11209632B2/example-9
- source: US11209632B2
- example: Example 9, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.3
- f_number: 2.2
- half_field_deg: 11.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Ricoh from the patent "Projection optical system and image projection device".
It has 6 elements with spherical surfaces only. The focal length is 31.3 mm at f/2.2, with a half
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
| 1 | 26.78 | 9.13 | 1.697 / 48.52 |  |
| 2 | -42.95 | 1.08 | air |  |
| 3 | -30.95 | 3.38 | 1.57501 / 41.51 |  |
| 4 | 11.46 | 4.17 | air |  |
| 5 | -11.816 | 7.86 | 1.8061 / 40.93 |  |
| 6 | -16.94 | 0.3 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 24.019 | 3.8 | 1.497 / 81.55 |  |
| 9 | -52.402 | 8.46 | air |  |
| 10 | 30.349 | 4.75 | 1.71736 / 29.52 |  |
| 11 | 14.095 | 1.43 | air |  |
| 12 | 16.708 | 10.74 | 1.497 / 81.55 |  |
| 13 | -37.443 | 1.47 | air |  |
| 14 | infinity | 20 | 1.58913 / 61.14 | plane plate |
| 15 | infinity | 6 | air |  |
| 16 | infinity | 1.1 | 1.51823 / 58.90 | plane plate |
| 17 | infinity | 3.95 | air |  |
| 18 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.3 | mm | 0.125 | printed | Table 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
