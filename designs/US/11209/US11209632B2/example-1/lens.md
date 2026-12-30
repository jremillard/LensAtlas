# Projection lens, 7 elements, 31.3 mm, f/2.2

- lens: US11209632B2/example-1
- source: US11209632B2
- example: Example 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.3
- f_number: 2.2
- half_field_deg: 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Ricoh from the patent "Projection optical system and image projection device".
It has 7 elements with spherical surfaces only. The focal length is 31.3 mm at f/2.2, with a half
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
| 1 | -117.14 | 5.7 | 1.757 / 47.82 |  |
| 2 | -44.165 | 0.7 | air |  |
| 3 | 23.414 | 4.3 | 1.801 / 34.97 |  |
| 4 | 721.8 | 1.5 | air |  |
| 5 | -68.832 | 8.77 | 1.69895 / 30.13 |  |
| 6 | 10.518 | 2.98 | air |  |
| 7 | infinity | 1.79 | air | stop |
| 8 | -11.963 | 5.13 | 1.804 / 46.58 |  |
| 9 | -14.14 | 10.4 | air |  |
| 10 | 28.305 | 4.57 | 1.59522 / 67.74 |  |
| 11 | -36.328 | 0.7 | air |  |
| 12 | 62.7 | 1 | 1.7495 / 35.28 |  |
| 13 | 15.327 | 2.32 | air |  |
| 14 | 20.1 | 9.2 | 1.59522 / 67.74 |  |
| 15 | -40.068 | 1.4 | air |  |
| 16 | infinity | 20 | 1.58913 / 61.14 | plane plate |
| 17 | infinity | 6 | air |  |
| 18 | infinity | 1.1 | 1.51823 / 58.90 | plane plate |
| 19 | infinity | 3.95 | air |  |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.3 | mm | 0.125 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
