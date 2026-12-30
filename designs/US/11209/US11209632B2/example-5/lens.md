# Projection lens, 7 elements, 31.8 mm, f/2.2

- lens: US11209632B2/example-5
- source: US11209632B2
- example: Example 5, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.8
- f_number: 2.2
- half_field_deg: 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Ricoh from the patent "Projection optical system and image projection device".
It has 7 elements with spherical surfaces only. The focal length is 31.8 mm at f/2.2, with a half
field of 11.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 303 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3950 | 4.5 | 1.51742 / 52.43 |  |
| 2 | -48.797 | 0.7 | air |  |
| 3 | 22.6 | 4.8 | 1.717 / 47.93 |  |
| 4 | 239.2 | 1.54 | air |  |
| 5 | -94.369 | 8.59 | 1.57501 / 41.51 |  |
| 6 | 9.241 | 4.44 | air |  |
| 7 | infinity | 1.7 | air | stop |
| 8 | -13.789 | 8.69 | 1.8044 / 39.59 |  |
| 9 | -18.268 | 4.23 | air |  |
| 10 | 23.198 | 5 | 1.497 / 81.55 |  |
| 11 | -37.5 | 0.7 | air |  |
| 12 | 39.889 | 1 | 1.71736 / 29.52 |  |
| 13 | 14.616 | 5.9 | air |  |
| 14 | 25.759 | 9.25 | 1.59522 / 67.74 |  |
| 15 | -32.654 | 1.41 | air |  |
| 16 | infinity | 20 | 1.58913 / 61.14 | plane plate |
| 17 | infinity | 6 | air |  |
| 18 | infinity | 1.1 | 1.51823 / 58.90 | plane plate |
| 19 | infinity | 3.95 | air |  |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.8 | mm | 0.127 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
