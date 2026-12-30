# Relay lens, 8 elements

- lens: US9632397B2/example-2
- source: US9632397B2
- example: Example 2, in text.md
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
has 8 elements with spherical surfaces only. It works at a magnification of 1.2.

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
| 5 | -70 | 4 | 1.59551 / 39.2 |  |
| 6 | -38.35 | 45 | air |  |
| 7 | 52.75 | 6 | 1.834 / 37.2 |  |
| 8 | -275.2 | 3.849 | air |  |
| 9 | 19.2 | 8.45 | 1.7859 / 44.2 |  |
| 10 | -216.5 | 1.2 | 1.74077 / 27.8 |  |
| 11 | 11.9 | 12.666 | air |  |
| 12 | infinity | 2.666 | air | stop |
| 13 | -12.15 | 1.2 | 1.76182 / 26.5 |  |
| 14 | -342.7 | 8 | 1.7859 / 44.2 |  |
| 15 | -17.8 | 5 | air |  |
| 16 | infinity | 5 | 1.83481 / 42.7 |  |
| 17 | -46.4 | 72.56 | air |  |
| 18 | 51.35 | 4 | 1.83481 / 42.7 |  |
| 19 | 118 | 4 | air |  |
| 20 | infinity | 0.7 | 1.5168 / 64.17 | plane plate |
| 21 | infinity | 3 | air |  |
| 22 | infinity | 2.3 | 1.5168 / 64.17 | plane plate |
| 23 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | paraxial distance of the image from surface 23, object at surface 1 |  | 0 | mm | 0.4 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This lens makes an image of one light modulator on a second one in a projector with two modulators
  one after the other. Both ends are telecentric, so the focal length is very long and means little.
  The table starts at the glass plate of the first modulator; the object touches surface 1.
- The patent prints no F-number and no focal length. The magnification of the table is 1.2.
- The table was read by an AI from the text of the patent and traced before it was taken.
