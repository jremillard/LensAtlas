# Wide-angle zoom projection lens, 1.1 times

- lens: US6580564B2/embodiment-3
- source: US6580564B2
- example: Table 3, in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- half_field_deg: 34.0
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a large picture from a short distance, for projectors with light valves. The table
runs from the screen to the panel. The flat glass at the end stands for the color prism. By Fuji
Photo Optical (Fujinon).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 34.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d9 | d15 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | inf | 0.754 | 0.452 | 0.78 | 0.562 | 0.46 |
| 2 | inf | 0.754 | 0.375 | 0.695 | 0.666 | 0.518 |
| 3 | inf | 0.754 | 0.329 | 0.639 | 0.708 | 0.577 |
| 4 | 30.65 | 0.634 | 0.585 | 0.78 | 0.562 | 0.46 |
| 5 | 30.65 | 0.634 | 0.507 | 0.695 | 0.666 | 0.518 |
| 6 | 30.65 | 0.634 | 0.462 | 0.639 | 0.708 | 0.577 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.199 | 0.609 | 1.51633 / 64.1 |  |
| 2 | 14.859 | 0.022 | air |  |
| 3 | 1.72 | 0.125 | 1.71300 / 53.9 |  |
| 4 | 1.107 | 0.627 | air |  |
| 5 | 12.109 | 0.111 | 1.83400 / 37.2 |  |
| 6 | 1.276 | d6 | air |  |
| 7 | -1.968 | 0.084 | 1.62041 / 60.3 |  |
| 8 | 4.238 | 0.303 | 1.51742 / 52.4 |  |
| 9 | -2.621 | d9 | air |  |
| 10 | -24.18 | 0.218 | 1.80400 / 46.6 |  |
| 11 | -2.481 | 0.008 | air |  |
| 12 | 5.746 | 0.159 | 1.84666 / 23.8 |  |
| 13 | -16.551 | 0.094 | air |  |
| 14 | -3.137 | 0.084 | 1.56883 / 56.4 |  |
| 15 | -9.864 | d15 | air |  |
| 16 | 26.646 | 0.238 | 1.49700 / 81.5 |  |
| 17 | -1.264 | 0.096 | 1.83400 / 37.2 |  |
| 18 | -1.722 | d18 | air |  |
| 19 | 1.168 | 0.223 | 1.80400 / 46.6 |  |
| 20 | -6.751 | 0.047 | 1.71736 / 29.5 |  |
| 21 | 0.908 | d21 | air |  |
| 22 | -1.129 | 0.058 | 1.84666 / 23.8 |  |
| 23 | 2.87 | 0.306 | 1.51633 / 64.1 |  |
| 24 | -1.788 | 0.008 | air |  |
| 25 | 10.239 | 0.286 | 1.77250 / 49.6 |  |
| 26 | -2.023 | 0.008 | air |  |
| 27 | 2.467 | 0.239 | 1.84666 / 23.8 |  |
| 28 | -36.618 | 0.195 | air |  |
| 29 | infinity | 1.192 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.258228 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 or the table of the spaces |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 3 or the table of the spaces |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 3 or the table of the spaces |
| m_4 | magnification | position 4 | -0.030234 |  | 0.0002 | printed | Table 3 (magnification at the wide-angle end, near point; printed as the inverse) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The text prints 1.780 for the space after surface 15 at the wide end. It must be 0.780: the spaces
  then have the same sum in all positions, and the printed focal length comes out.
- The field is that of the wide end.
- Positions 1 to 3 are for a far screen, 4 to 6 for a near one. The distance of the near screen,
  30.65, is not printed; it follows from the printed magnification. The image then stays in the same
  place in all six positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
