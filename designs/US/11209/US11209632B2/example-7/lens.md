# Projection lens, 6 elements, 32.8 mm, f/2.2

- lens: US11209632B2/example-7
- source: US11209632B2
- example: Example 7, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 32.8
- f_number: 2.2
- half_field_deg: 11.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Ricoh from the patent "Projection optical system and image projection device".
It has 6 elements with spherical surfaces only. The focal length is 32.8 mm at f/2.2, with a half
field of 11.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 303 from surface 1.
- Stop: 9.16 behind surface 2, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.321 | 10 | 1.67003 / 47.23 |  |
| 2 | -140.8 | 10.01 | air |  |
| 3 | infinity | 0.8 | air |  |
| 4 | -20.186 | 0.9 | 1.5927 / 35.31 |  |
| 5 | 16.805 | 2.33 | air |  |
| 6 | -17.189 | 8.88 | 1.804 / 46.58 |  |
| 7 | -20.28 | 0.41 | air |  |
| 8 | 33.526 | 5.56 | 1.497 / 81.55 |  |
| 9 | -30.349 | 5.46 | air |  |
| 10 | 25.048 | 3.87 | 1.80518 / 25.43 |  |
| 11 | 16.965 | 5.03 | air |  |
| 12 | 25.663 | 10 | 1.497 / 81.55 |  |
| 13 | -34.04 | 1.48 | air |  |
| 14 | infinity | 20 | 1.58913 / 61.14 | plane plate |
| 15 | infinity | 6 | air |  |
| 16 | infinity | 1.1 | 1.51823 / 58.90 | plane plate |
| 17 | infinity | 3.95 | air |  |
| 18 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.8 | mm | 0.131 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: not given in the text. Taken here: the light leaves the display parallel to the axis, as in
  most projectors of this kind. The stop is put where a ray that is parallel to the axis there
  crosses the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
