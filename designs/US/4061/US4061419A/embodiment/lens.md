# Zoom reproduction lens, 6 elements, 328.45 to 346.99 mm

- lens: US4061419A/embodiment
- source: US4061419A
- example: Table, item 8 in text.md
- type: zoom reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 328.45 to 346.99
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom reproduction lens by Xerox Corporation from the patent "Variable magnification lens system".
It has 6 elements with spherical surfaces only. The focal length is 328.45 to 346.99 mm. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d2 | d6 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 346.99 | 633.55118 | 1.32131 | 10.617455 | 10.617455 | 1.32131 | 639.1644 |
| 2 | 342.97 | 713.07223 | 1.74549 | 10.193275 | 10.193275 | 1.74549 | 559.8467 |
| 3 | 328.45 | 801.66997 | 3.40436 | 8.534145 | 8.534145 | 3.40436 | 472.0272 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.59093 | 18.3327 | 1.5891 / 61.27 | element 1 |
| 2 | 803.84066 | d2 | air |  |
| 3 | 944.25897 | 7.48157 | 1.5919 / 48.51 | element 2 |
| 4 | 50.66843 | 9.55523 | air |  |
| 5 | 90.96731 | 7.83895 | 1.6031 / 60.6 | element 3 |
| 6 | 156.23565 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -156.23565 | 7.83895 | 1.6031 / 60.6 | element 4 |
| 9 | -90.96731 | 9.55523 | air |  |
| 10 | -50.66843 | 7.48157 | 1.5919 / 48.51 | element 5 |
| 11 | -944.25897 | d11 | air |  |
| 12 | -803.84066 | 18.3327 | 1.5891 / 61.27 | element 6 |
| 13 | -63.59093 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -1.007 |  | 0.004 | printed | text.md, table |
| magnification_2 | magnification | position 2 | -0.8 |  | 0.004 | printed | text.md, table |
| magnification_3 | magnification | position 3 | -0.615 |  | 0.004 | printed | text.md, table |
| image_1 | image distance from the last surface | position 1 | 638.39 | mm | 2 | printed | text.md, table |
| image_2 | image distance from the last surface | position 2 | 558.87 | mm | 2 | printed | text.md, table |
| image_3 | image distance from the last surface | position 3 | 470.27 | mm | 2 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the aperture stop stands in the middle, the lens is symmetrical about it. It is a row of its
  own here, so the numbers of the surfaces behind it are one higher than in the patent.
- The patent prints all lengths in inches. They are converted to mm here (1 inch = 25.4 mm).
- Printed magnifications: 1.007, 0.800 and 0.615. The paper and the picture stay in place; the two
  inner pairs of lenses and the whole lens move.
- Printed image distances: 638.39, 558.87, 470.27 mm.
- The focal lengths are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
