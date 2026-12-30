# Wide-angle zoom projection lens, 1.43 times

- lens: US6580564B2/embodiment-1
- source: US6580564B2
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- half_field_deg: 34.3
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
- Half field: 34.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d10 | d17 | d21 | d25 |
|---|---|---|---|---|---|---|
| 1 | inf | 0.125 | 0.776 | 0.94 | 0.302 | 0.215 |
| 2 | inf | 0.125 | 0.555 | 0.769 | 0.378 | 0.53 |
| 3 | inf | 0.125 | 0.346 | 0.51 | 0.499 | 0.879 |
| 4 | 44.52 | 0.07 | 0.824 | 0.94 | 0.302 | 0.215 |
| 5 | 44.52 | 0.07 | 0.603 | 0.769 | 0.378 | 0.53 |
| 6 | 44.52 | 0.07 | 0.393 | 0.51 | 0.499 | 0.879 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.872 | 0.373 | 1.71300 / 53.9 |  |
| 2 | 7.727 | 0.008 | air |  |
| 3 | 2.331 | 0.129 | 1.77250 / 49.6 |  |
| 4 | 1.18 | 0.331 | air |  |
| 5 | 3.203 | 0.106 | 1.71300 / 53.9 |  |
| 6 | 1.232 | 0.451 | air |  |
| 7 | -2.26 | 0.1 | 1.48749 / 70.4 |  |
| 8 | -2.089 | d8 | air |  |
| 9 | -2.522 | 0.099 | 1.49700 / 81.6 |  |
| 10 | 4.434 | d10 | air |  |
| 11 | -2.649 | 0.084 | 1.84666 / 23.8 |  |
| 12 | 8.792 | 0.208 | 1.80420 / 46.5 |  |
| 13 | -2.667 | 0.006 | air |  |
| 14 | -91.047 | 0.129 | 1.80518 / 25.5 |  |
| 15 | -3.869 | 0.006 | air |  |
| 16 | 2.917 | 0.228 | 1.80518 / 25.5 |  |
| 17 | 15.061 | d17 | air |  |
| 18 | 1.416 | 0.069 | 1.80518 / 25.5 |  |
| 19 | 1.108 | 0.079 | air |  |
| 20 | 1.202 | 0.383 | 1.51823 / 59.0 |  |
| 21 | -4.805 | d21 | air |  |
| 22 | 14.914 | 0.048 | 1.80518 / 25.5 |  |
| 23 | 1.255 | 0.074 | air |  |
| 24 | 3.641 | 0.125 | 1.80610 / 40.7 |  |
| 25 | -5.57 | d25 | air |  |
| 26 | -1.16 | 0.088 | 1.80518 / 25.5 |  |
| 27 | 13.72 | 0.279 | 1.48749 / 70.4 |  |
| 28 | -1.499 | 0.006 | air |  |
| 29 | 6.854 | 0.264 | 1.71300 / 53.9 |  |
| 30 | -2.454 | 0.006 | air |  |
| 31 | 3.405 | 0.184 | 1.84666 / 23.8 |  |
| 32 | -478.767 | 0.396 | air |  |
| 33 | infinity | 1.344 | 1.51633 / 64.1 |  |
| 34 | infinity | 0.03832919 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 or the table of the spaces |
| f_2 | focal length | position 2 | 1.18 | mm | 0.00472 | printed | Table 1 or the table of the spaces |
| f_3 | focal length | position 3 | 1.43 | mm | 0.00572 | printed | Table 1 or the table of the spaces |
| m_4 | magnification | position 4 | -0.021532 |  | 0.0002 | printed | Table 1 (magnification at the wide-angle end, near point; printed as the inverse) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The text prints 0.302 for the space after surface 21 in the middle position with a near screen. It
  must be 0.378, as for the far screen: only surfaces 8 and 10 move for focusing. The image place
  agrees.
- The field is that of the wide end.
- Positions 1 to 3 are for a far screen, 4 to 6 for a near one. The distance of the near screen,
  44.52, is not printed; it follows from the printed magnification. The image then stays in the same
  place in all six positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
