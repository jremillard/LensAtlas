# Relay lens, 8 elements

- lens: US9632397B2/example-1
- source: US9632397B2
- example: Example 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Seiko Epson from the patent "Projector with series positioned pixel matrices". It
has 8 elements with spherical surfaces only. It works at a magnification of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.0001 from surface 1.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.3 | 1.5168 / 64.17 | plane plate |
| 2 | infinity | 3 | air |  |
| 3 | infinity | 0.7 | 1.5168 / 64.17 | plane plate |
| 4 | infinity | 4 | air |  |
| 5 | -220 | 4 | 1.84666 / 23.8 |  |
| 6 | -52.9245 | 45 | air |  |
| 7 | 35.38369 | 4.5 | 1.8044 / 39.6 |  |
| 8 | infinity | 0.5 | air |  |
| 9 | 14.66884 | 6.5 | 1.79952 / 42.2 |  |
| 10 | infinity | 1.2 | 1.76182 / 26.5 |  |
| 11 | 9.389741 | 6.16 | air |  |
| 12 | infinity | 6.16 | air | stop |
| 13 | -9.38974 | 1.2 | 1.76182 / 26.5 |  |
| 14 | infinity | 6.5 | 1.79952 / 42.2 |  |
| 15 | -14.6688 | 0.5 | air |  |
| 16 | infinity | 4.5 | 1.8044 / 39.6 |  |
| 17 | -35.3837 | 45 | air |  |
| 18 | 52.9 | 4 | 1.84666 / 23.8 |  |
| 19 | 220 | 4 | air |  |
| 20 | infinity | 0.7 | 1.5168 / 64.17 | plane plate |
| 21 | infinity | 3 | air |  |
| 22 | infinity | 2.3 | 1.5168 / 64.17 | plane plate |
| 23 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification, absolute value, object at surface 1 |  | 1 |  | 0.003 | printed | text: equal magnification |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This lens makes an image of one light modulator on a second one in a projector with two modulators
  one after the other. Both ends are telecentric, so the focal length is very long and means little.
  The table starts at the glass plate of the first modulator; the object touches surface 1.
- The patent prints no F-number and no focal length. The text calls the lens symmetric, with equal
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
