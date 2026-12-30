# Fisheye lens, 5 elements

- lens: US10295800B2/table-3
- source: US10295800B2
- example: Table 3, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Ability from the patent "Optical lens". It has 5 elements with spherical surfaces
only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.651 | 2.15 | 1.755 / 52.3 |  |
| 2 | 1.965 | 0.91 | air |  |
| 3 | 3.439 | 1.74 | 1.73 / 28.46 |  |
| 4 | 2.278 | 0.33 | air |  |
| 5 | infinity | 0.03 | air | stop |
| 6 | 6.599 | 4.45 | 1.88 / 40.8 |  |
| 7 | -3.536 | 0.1 | air |  |
| 8 | 4.84 | 1.88 | 1.62 / 60.3 |  |
| 9 | -3.862 | 0.45 | 2.1 / 17.01 |  |
| 10 | -12.77 | 0.303 | air |  |
| 11 | infinity | 0.3 | air |  |
| 12 | infinity | 0.3 | 1.52 / 64.2 | plane plate |
| 13 | infinity | 2 | air |  |
| 14 | infinity | 0.4 | 1.52 / 64.2 | plane plate |
| 15 | infinity | 0.05 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.05 | mm | 0.043 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints "0.0.3" for the space after the stop. 0.03 is used: with it the picture is sharp
  from the axis to 60 degrees and lies at the printed place.
- Surfaces S9 and S10 of the patent are the same cemented surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
