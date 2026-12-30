# Relay of a projector with a curved mirror, 1:1, table 4

- lens: US6896374B2/table-4
- source: US6896374B2
- example: Table 4, in text.md
- type: projection
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- wavelength_um: 0.5461
- reading: AI

## Description

A part of a projector with tilting mirrors, by Zeiss. Lenses and a curved mirror copy the picture of
the light modulator at its own size, next to it. The light passes the lenses twice. A second lens
(not in the patent) throws this picture onto the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number: 1.489144, 1.624081 and
  1.518722 are the values of the Schott glasses FK5, F2 and BK7 at that line. The patent does not
  say it.

## System

- Object at a distance of 0.5 from surface 1.
- Stop: surface 11.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.510452/60.98 | cover glass of the light modulator |
| 2 | sphere | infinity | 2.54 | air |  |
| 3 | sphere | infinity | 30 | 1.518722/63.96 | color prism |
| 4 | sphere | infinity | 5 | air |  |
| 5 | sphere | 289.85 | 16 | 1.655687/44.67 |  |
| 6 | sphere | -97.579 | 17.11 | air |  |
| 7 | sphere | 176.861 | 12.3 | 1.518722/63.96 |  |
| 8 | sphere | -132.09 | 24.22 | air |  |
| 9 | sphere | -1112 | 15 | 1.550987/45.47 |  |
| 10 | sphere | 155.641 | 14.76 | air |  |
| 11 | sphere | -128.878 | -14.76 | mirror | curved mirror, stop |
| 12 | sphere | 155.641 | -15 | 1.550987/45.47 | way back |
| 13 | sphere | -1112 | -24.22 | air |  |
| 14 | sphere | -132.09 | -12.3 | 1.518722/63.96 | way back |
| 15 | sphere | 176.861 | -17.11 | air |  |
| 16 | sphere | -97.579 | -16 | 1.655687/44.67 | way back |
| 17 | sphere | 289.85 | -5 | air |  |
| 18 | sphere | infinity | -30 | 1.518722/63.96 | way back |
| 19 | sphere | infinity | -2.54 | air |  |
| 20 | sphere | infinity | -3 | 1.510452/60.98 | way back |
| 21 | sphere | infinity | -0.5 | air |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text |
| image | distance from the last surface to the image |  | 0.5 | mm | 0.15 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent ends at the mirror. The way back through the same surfaces was added here,
  since the text says that the image path is a mirror image of the object path.
- Stop: the curved mirror. The text says that it separates bright and dark pixels, but does not call
  it the stop.
- Two lenses in front, which light the modulator through the same lenses from the side, are in other
  tables and were left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
