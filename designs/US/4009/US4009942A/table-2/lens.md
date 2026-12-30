# Interchangeable zoom part and relay for a television camera, 11 to 110 mm

- lens: US4009942A/table-2
- source: US4009942A
- example: Table 2
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A television zoom lens whose front part can be taken off at a parallel beam. The front part has a
focusing group, a variator, a compensator and a fixed group in front of the stop; the relay lens
behind the 55 mm space stays on the camera and also fits the other front part of this patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 21. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d8 | d13 | d16 |
|---|---|---|---|
| 1 | 0.29 | 61.77 | 3.98 |
| 2 | 60.06 | 2 | 3.98 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.9 | 4 | 1.69895 / 30.1 |  |
| 2 | 76.2 | 1.85 | air |  |
| 3 | 77.2 | 18 | 1.43387 / 95.1 |  |
| 4 | -352.4 | 0.2 | air |  |
| 5 | 85.1 | 12.9 | 1.43387 / 95.1 |  |
| 6 | -3676 | 0.2 | air |  |
| 7 | 65.4 | 4.5 | 1.69680 / 55.7 |  |
| 8 | 70.7 | d8 | air |  |
| 9 | infinity | 1.5 | 1.713 / 54 |  |
| 10 | 27.2 | 8.55 | air |  |
| 11 | -39.8 | 1.5 | 1.713 / 54 |  |
| 12 | 27.5 | 5.5 | 1.80518 / 25.4 |  |
| 13 | 307.9 | d13 | air |  |
| 14 | -34.7 | 1.25 | 1.80610 / 40.8 |  |
| 15 | 25.8 | 4.65 | 1.80518 / 25.4 |  |
| 16 | -689.9 | d16 | air |  |
| 17 | -306.5 | 1.5 | 1.69895 / 30.1 |  |
| 18 | 40.5 | 8 | 1.51633 / 64.1 |  |
| 19 | -48.7 | 0.2 | air |  |
| 20 | 75.7 | 4.5 | 1.67003 / 47.3 |  |
| 21 | -85.8 | 55 | air |  |
| 22 | 210.5 | 1.8 | 1.80610 / 40.8 |  |
| 23 | 41.1 | 1 | air |  |
| 24 | 43.8 | 8.25 | 1.60311 / 60.7 |  |
| 25 | -156.9 | 0.2 | air |  |
| 26 | 65.9 | 4.25 | 1.48749 / 70.1 |  |
| 27 | 202.1 | 0.65 | air |  |
| 28 | 51.4 | 1.5 | 1.80518 / 25.4 |  |
| 29 | 29.4 | 8 | 1.62280 / 57.0 |  |
| 30 | -185.2 | 44.81568 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11 | mm | 0.7 | printed | table of the spaces |
| f_2 | focal length | position 2 | 110 | mm | 7 | printed | table of the spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6: the table prints the radius -367.6. With it the image moves by 26 mm between the two
  zoom positions and the long focal length would be 262 mm. With -3676 the image stays within 0.02
  mm, lies at the same place as in table 1 with the same relay lens, and the light on the axis
  focuses best. No other change of a single digit does this.
- The focal lengths 11 and 110 mm in the head of the table of the spaces are nominal, so their
  tolerance is wide. The table gives 11.6 and 116 mm.
- Stop: the text puts it behind the fixed group, in the 55 mm space in front of the relay lens, and
  prints no distance. It may also stand in front of that group.
- The dichroic layer and the prism blocks of the camera are not in the table.
- The table prints each index one row below the first surface of its lens. Which glass belongs to
  which lens was confirmed by tracing.
- The table was read by an AI from the text of the patent and traced before it was taken.
