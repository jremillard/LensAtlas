# Zoom lens for a microfilm projector, 114 to 79.6 mm, table 1

- lens: US4938572A/table-1
- source: US4938572A
- example: Table 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 114 to 79.6
- f_number: 8
- magnification: -0.1 to -0.0667
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for the screen of a microfilm reader, by Minolta. The table runs from the screen to the
film. The lens enlarges 10 to 15 times. Surfaces 16 and 17 are the glass plate that holds the film.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Aperture: see the table.
- Field: not given in the text.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d4 | d11 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 114 | 8 | not given | 1240.0281 | 2 | 2.5 | 94.198 | 0.107639 |
| 2 | 94.1 | 8 | not given | 1240.0084 | 22.88 | 28.213 | 47.563 | 0.104474 |
| 3 | 79.6 | 8 | not given | 1239.9943 | 32.682 | 60.08 | 5.9 | 0.099058 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.182 | 2.2 | 1.8061 / 33.27 | element 1 |
| 2 | 29.035 | 6.283 | air |  |
| 3 | 28.868 | 3.5 | 1.80518 / 25.43 | element 2 |
| 4 | 33.782 | d4 | air |  |
| 5 | 29.991 | 5.5 | 1.67 / 57.31 | element 3 |
| 6 | 253.349 | 3.223 | air |  |
| 7 | -75.305 | 8 | 1.64769 / 33.84 | element 4 |
| 8 | 28.222 | 2.814 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 62.888 | 3 | 1.67 / 57.31 | element 5 |
| 11 | -49.135 | d11 | air |  |
| 12 | -47.3 | 4.238 | 1.7433 / 49.22 | element 6 |
| 13 | -33.749 | 4.669 | air |  |
| 14 | -32.298 | 2.868 | 1.48749 / 70.44 | element 7 |
| 15 | -123.192 | d15 | air |  |
| 16 | infinity | 3 | 1.5168 / 64.2 | glass plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 114 | mm | 0.456 | printed | table |
| f_2 | focal length | position 2 | 94.1 | mm | 0.376 | printed | table |
| f_3 | focal length | position 3 | 79.6 | mm | 0.318 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. The patent names the magnifications 10, 12.5 and 15 for the
  three positions. The distance was calculated from them. In all three positions, and in both
  examples, the screen is then 1390.0 mm in front of the last glass surface, and the film lies 0.1
  to 0.2 mm behind it. This confirms the table.
- F-number: it is the effective one, on the side of the film. The patent prints 8.0 to 11.0. It is
  not said which position has which, so 8 is used for all.
- Stop: the patent lists two spaces between the surfaces of the second and third element of the
  middle group, without a line for the stop. The text puts the stop into this group, so it is taken
  to be between these two spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
