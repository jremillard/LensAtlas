# Wide-angle zoom projection lens, 1.1 times

- lens: US6580564B2/embodiment-4
- source: US6580564B2
- example: Table 4, in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- half_field_deg: 38.9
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
- Half field: 38.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d9 | d15 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | inf | 0.878 | 0.559 | 0.76 | 0.663 | 0.55 |
| 2 | inf | 0.878 | 0.461 | 0.695 | 0.743 | 0.632 |
| 3 | inf | 0.878 | 0.404 | 0.659 | 0.689 | 0.778 |
| 4 | 36.86 | 0.704 | 0.745 | 0.76 | 0.663 | 0.55 |
| 5 | 36.86 | 0.704 | 0.648 | 0.695 | 0.743 | 0.632 |
| 6 | 36.86 | 0.704 | 0.591 | 0.659 | 0.689 | 0.778 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.72 | 0.706 | 1.72916 / 54.7 |  |
| 2 | 9.41 | 0.048 | air |  |
| 3 | 2.529 | 0.151 | 1.83481 / 42.7 |  |
| 4 | 1.316 | 0.704 | air |  |
| 5 | 12.409 | 0.134 | 1.83400 / 37.2 |  |
| 6 | 1.486 | d6 | air |  |
| 7 | -2.732 | 0.1 | 1.83481 / 42.7 |  |
| 8 | 3.396 | 0.425 | 1.68893 / 31.1 |  |
| 9 | -2.906 | d9 | air |  |
| 10 | -34.977 | 0.24 | 1.83481 / 42.7 |  |
| 11 | -3.164 | 0.058 | air |  |
| 12 | 4.702 | 0.184 | 1.80518 / 25.4 |  |
| 13 | -1235.18 | 0.094 | air |  |
| 14 | -4.64 | 0.1 | 1.78590 / 44.2 |  |
| 15 | -17.464 | d15 | air |  |
| 16 | 25.385 | 0.307 | 1.56384 / 60.7 |  |
| 17 | -1.381 | 0.116 | 1.83400 / 37.2 |  |
| 18 | -2.036 | d18 | air |  |
| 19 | 1.349 | 0.17 | 1.83481 / 42.7 |  |
| 20 | -11.991 | 0.057 | 1.75520 / 27.5 |  |
| 21 | 1.103 | d21 | air |  |
| 22 | -1.247 | 0.07 | 1.84666 / 23.8 |  |
| 23 | 2.645 | 0.347 | 1.49700 / 81.5 |  |
| 24 | -1.887 | 0.105 | air |  |
| 25 | 24.567 | 0.376 | 1.69680 / 55.5 |  |
| 26 | -2.073 | 0.01 | air |  |
| 27 | 3.141 | 0.303 | 1.84666 / 23.8 |  |
| 28 | -9.577 | 0.234 | air |  |
| 29 | infinity | 1.433 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.3271166 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 or the table of the spaces |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 4 or the table of the spaces |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 4 or the table of the spaces |
| m_4 | magnification | position 4 | -0.025458 |  | 0.0002 | printed | Table 4 (magnification at the wide-angle end, near point; printed as the inverse) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The text prints 1.760 for the space after surface 15 at the wide end. It must be 0.760: the spaces
  then have the same sum in all positions, and the printed focal length comes out.
- The field is that of the wide end.
- Positions 1 to 3 are for a far screen, 4 to 6 for a near one. The distance of the near screen,
  36.86, is not printed; it follows from the printed magnification. The image then stays in the same
  place in all six positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
