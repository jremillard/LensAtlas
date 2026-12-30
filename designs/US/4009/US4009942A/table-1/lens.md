# Interchangeable zoom part and relay for a television camera, 8.5 to 55 mm

- lens: US4009942A/table-1
- source: US4009942A
- example: Table 1
- type: zoom lens
- elements: 21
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
- Stop: not given in the text. Use surface 28. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d13 | d20 | d23 |
|---|---|---|---|
| 1 | 0.92 | 0.75 | 47.97 |
| 2 | 45.42 | 2.08 | 2.14 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.9 | 2.5 | 1.6968 / 53.7 |  |
| 2 | 34 | 12.8 | air |  |
| 3 | -79.1 | 2.25 | 1.6516 / 58.6 |  |
| 4 | 143.6 | 0.2 | air |  |
| 5 | 62.6 | 5 | 1.69895 / 30.1 |  |
| 6 | 123.3 | 15.5 | air |  |
| 7 | 398.7 | 7.75 | 1.56873 / 63.1 |  |
| 8 | -64.4 | 0.2 | air |  |
| 9 | 85.2 | 2.5 | 1.80518 / 25.4 |  |
| 10 | 41.1 | 14.25 | 1.56873 / 63.1 |  |
| 11 | -115.3 | 0.2 | air |  |
| 12 | 39.5 | 5.5 | 1.48749 / 70.1 |  |
| 13 | 75.5 | d13 | air |  |
| 14 | 53.5 | 1 | 1.7725 / 49.6 |  |
| 15 | 17.6 | 5.6 | air |  |
| 16 | -19.2 | 0.9 | 1.8160 / 46.8 |  |
| 17 | 24.4 | 3.3 | 1.92286 / 21.3 |  |
| 18 | -144.7 | 2 | air |  |
| 19 | -38.9 | 1 | 1.6968 / 55.7 |  |
| 20 | -627.9 | d20 | air |  |
| 21 | 117.9 | 1 | 1.7552 / 27.5 |  |
| 22 | 34.6 | 6.25 | 1.6228 / 57.0 |  |
| 23 | -35.3 | d23 | air |  |
| 24 | -44.1 | 7 | 1.53256 / 45.9 |  |
| 25 | -20.9 | 1.5 | 1.80610 / 40.8 |  |
| 26 | -40.6 | 0.2 | air |  |
| 27 | 121.4 | 8 | 1.53256 / 45.9 |  |
| 28 | -64.8 | 55 | air |  |
| 29 | 210.5 | 1.8 | 1.80610 / 40.8 |  |
| 30 | 41.1 | 1 | air |  |
| 31 | 43.8 | 8.25 | 1.60311 / 60.7 |  |
| 32 | -156.9 | 0.2 | air |  |
| 33 | 65.9 | 4.25 | 1.48749 / 70.1 |  |
| 34 | 202.1 | 0.65 | air |  |
| 35 | 51.4 | 1.5 | 1.80518 / 25.4 |  |
| 36 | 29.4 | 8 | 1.62280 / 57.0 |  |
| 37 | -185.2 | 44.72936 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.2 | printed | table of the spaces |
| f_2 | focal length | position 2 | 55 | mm | 1.4 | printed | table of the spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 30: the table prints the radius 41.4. The same relay lens in table 2 has 41.1 (surface
  23), and with 41.1 both focal lengths come closer to the printed ones, so 41.1 is used.
- The focal lengths 8.5 and 55 mm in the head of the table of the spaces are nominal, so their
  tolerance is wide. The table gives 8.40 and 53.8 mm.
- Stop: the text puts it behind the fixed group, in the 55 mm space in front of the relay lens, and
  prints no distance. It may also stand in front of that group.
- The dichroic layer and the prism blocks of the camera are not in the table.
- The table prints each index one row below the first surface of its lens. Which glass belongs to
  which lens was confirmed by tracing.
- The table was read by an AI from the text of the patent and traced before it was taken.
