# Wide-angle zoom projection lens, 1.43 times

- lens: US6580564B2/embodiment-2
- source: US6580564B2
- example: Table 2, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- half_field_deg: 34.4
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
- Half field: 34.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d10 | d17 | d21 | d25 |
|---|---|---|---|---|---|---|
| 1 | inf | 0.093 | 0.805 | 1.024 | 0.146 | 0.158 |
| 2 | inf | 0.093 | 0.57 | 0.804 | 0.279 | 0.48 |
| 3 | inf | 0.093 | 0.347 | 0.468 | 0.444 | 0.874 |
| 4 | 44.72 | 0.035 | 0.849 | 1.024 | 0.146 | 0.158 |
| 5 | 44.72 | 0.035 | 0.615 | 0.804 | 0.279 | 0.48 |
| 6 | 44.72 | 0.035 | 0.392 | 0.468 | 0.444 | 0.874 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.964 | 0.319 | 1.71300 / 53.9 |  |
| 2 | 16.234 | 0.008 | air |  |
| 3 | 2.863 | 0.129 | 1.77250 / 49.6 |  |
| 4 | 1.267 | 0.328 | air |  |
| 5 | 4.025 | 0.107 | 1.71300 / 53.9 |  |
| 6 | 1.595 | 0.496 | air |  |
| 7 | -1.606 | 0.1 | 1.48749 / 70.4 |  |
| 8 | -1.772 | d8 | air |  |
| 9 | -2.488 | 0.099 | 1.49700 / 81.6 |  |
| 10 | 4.449 | d10 | air |  |
| 11 | -8.421 | 0.084 | 1.84666 / 23.8 |  |
| 12 | 2.674 | 0.317 | 1.80420 / 46.5 |  |
| 13 | -3.278 | 0.006 | air |  |
| 14 | 4.031 | 0.171 | 1.80518 / 25.5 |  |
| 15 | -19.471 | 0.006 | air |  |
| 16 | 4.128 | 0.251 | 1.80518 / 25.5 |  |
| 17 | 29.01 | d17 | air |  |
| 18 | 1.433 | 0.069 | 1.80518 / 25.5 |  |
| 19 | 1.096 | 0.088 | air |  |
| 20 | 1.151 | 0.236 | 1.51823 / 59.0 |  |
| 21 | -10.896 | d21 | air |  |
| 22 | 5.735 | 0.048 | 1.80518 / 25.5 |  |
| 23 | 1.171 | 0.113 | air |  |
| 24 | 9.898 | 0.109 | 1.80610 / 40.7 |  |
| 25 | -4.729 | d25 | air |  |
| 26 | -1.168 | 0.088 | 1.80518 / 25.5 |  |
| 27 | 3.195 | 0.316 | 1.48749 / 70.4 |  |
| 28 | -1.639 | 0.006 | air |  |
| 29 | 7.261 | 0.305 | 1.71300 / 53.9 |  |
| 30 | -2.091 | 0.006 | air |  |
| 31 | 3.391 | 0.22 | 1.84666 / 23.8 |  |
| 32 | -16.494 | 0.397 | air |  |
| 33 | infinity | 1.348 | 1.51633 / 64.1 |  |
| 34 | infinity | 0.03267905 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 or the table of the spaces |
| f_2 | focal length | position 2 | 1.18 | mm | 0.00472 | printed | Table 2 or the table of the spaces |
| f_3 | focal length | position 3 | 1.43 | mm | 0.00572 | printed | Table 2 or the table of the spaces |
| m_4 | magnification | position 4 | -0.021578 |  | 0.0002 | printed | Table 2 (magnification at the wide-angle end, near point; printed as the inverse) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The text prints 0.434 and 0.599 for the space after surface 21 in the middle and long positions.
  They must be 0.279 and 0.444, 0.155 less each: the first and last groups stand still, so the
  spaces must have the sum of the wide position. Then both printed focal lengths and a steady image
  place come out; with the printed numbers the focal lengths are 1.27 and 1.56.
- The field is that of the wide end.
- Positions 1 to 3 are for a far screen, 4 to 6 for a near one. The distance of the near screen,
  44.72, is not printed; it follows from the printed magnification. The image then stays in the same
  place in all six positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
