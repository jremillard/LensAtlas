# Zoom lens for a microfilm projector, 113.8 to 79.8 mm, table 2

- lens: US4938572A/table-2
- source: US4938572A
- example: Table 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 113.8 to 79.8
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
| 1 | 113.8 | 8 | not given | 1243.4255 | 2.043 | 2.494 | 92.766 | 0.179943 |
| 2 | 94 | 8 | not given | 1243.437 | 21.483 | 15.467 | 60.354 | 0.190203 |
| 3 | 79.8 | 8 | not given | 1243.4366 | 33.754 | 30.718 | 32.832 | 0.170166 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.179 | 2.2 | 1.834 / 37.34 | element 1 |
| 2 | 29.867 | 4.39 | air |  |
| 3 | 29.577 | 3.5 | 1.7552 / 27.51 | element 2 |
| 4 | 39.156 | d4 | air |  |
| 5 | 29.022 | 4 | 1.6968 / 55.43 | element 3 |
| 6 | 338.915 | 2.41 | air |  |
| 7 | -54.049 | 6.79 | 1.64769 / 33.88 | element 4 |
| 8 | 29.959 | 2 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 81.06 | 4.95 | 1.6968 / 55.43 | element 5 |
| 11 | -39.251 | d11 | air |  |
| 12 | -50.249 | 4.24 | 1.74077 / 27.76 | element 6 |
| 13 | -36.674 | 7.41 | air |  |
| 14 | -34.029 | 2.87 | 1.56732 / 42.84 | element 7 |
| 15 | -137.546 | d15 | air |  |
| 16 | infinity | 3 | 1.5168 / 64.2 | glass plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 113.8 | mm | 0.455 | printed | table |
| f_2 | focal length | position 2 | 94 | mm | 0.376 | printed | table |
| f_3 | focal length | position 3 | 79.8 | mm | 0.319 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. The patent names the magnifications 10, 12.5 and 15 for the
  three positions. The distance was calculated from them. In all three positions, and in both
  examples, the screen is then 1390.0 mm in front of the last glass surface, and the film lies 0.1
  to 0.2 mm behind it. This confirms the table.
- F-number: it is the effective one, on the side of the film. The patent prints 8.0 to 10.8. It is
  not said which position has which, so 8 is used for all.
- Stop: the patent lists two spaces between the surfaces of the second and third element of the
  middle group, without a line for the stop. The text puts the stop into this group, so it is taken
  to be between these two spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
