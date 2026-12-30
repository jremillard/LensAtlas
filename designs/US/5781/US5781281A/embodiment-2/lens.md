# Zoom objective of a viewfinder that also sends out a measuring beam, 9.95 to 26.56 mm

- lens: US5781281A/embodiment-2
- source: US5781281A
- example: Table 3 (embodiment 2), in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The objective of the viewfinder of a camera, by Fuji. It has three single lenses, and two of them
move for zooming. A half mirror behind it lets an infrared diode send its measuring beam out through
the same lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d2 | d4 | d6 |
|---|---|---|---|
| 1 | 6.19 | 7.45 | 17.4461 |
| 2 | 0.75 | 0.75 | 29.377 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.404 | 0.9 | 1.62041 |  |
| 2 | 7.653 | d2 | air |  |
| 3 | 9.313 | 1.4 | 1.51633 |  |
| 4 | 11.388 | d4 | air |  |
| 5 | 11.463 | 2 | 1.51633 |  |
| 6 | -12.462 | d6 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.95 | mm | 0.0398 | printed | text |
| f_2 | focal length | position 2 | 26.56 | mm | 0.106 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives 25 mm of prism glass behind the lenses. It was left out, because its distance is
  not given. The last thickness is the paraxial image without the prism.
- The table was read by an AI from the text of the patent and traced before it was taken.
