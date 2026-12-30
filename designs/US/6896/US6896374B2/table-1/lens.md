# Relay of a projector with a curved mirror, 1:1, table 1

- lens: US6896374B2/table-1
- source: US6896374B2
- example: Table 1, in text.md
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

- Object at a distance of 0.76 from surface 1.
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.489144/70.23 | cover glass of the light modulator |
| 2 | sphere | infinity | 29.64 | air |  |
| 3 | sphere | infinity | 19 | 1.489144/70.23 |  |
| 4 | sphere | -111.67618 | 3.53 | air |  |
| 5 | sphere | 237.40174 | 22.53 | 1.489144/70.23 |  |
| 6 | sphere | -131.61016 | 25.35 | air |  |
| 7 | sphere | 124.28582 | 20 | 1.624081/36.11 |  |
| 8 | sphere | 96.40134 | 41.66 | air |  |
| 9 | sphere | -161.74108 | -41.66 | mirror | curved mirror, stop |
| 10 | sphere | 96.40134 | -20 | 1.624081/36.11 | way back |
| 11 | sphere | 124.28582 | -25.35 | air |  |
| 12 | sphere | -131.61016 | -22.53 | 1.489144/70.23 | way back |
| 13 | sphere | 237.40174 | -3.53 | air |  |
| 14 | sphere | -111.67618 | -19 | 1.489144/70.23 | way back |
| 15 | sphere | infinity | -29.64 | air |  |
| 16 | sphere | infinity | -3 | 1.489144/70.23 | way back |
| 17 | sphere | infinity | -0.76 | air |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent ends at the mirror. The way back through the same surfaces was added here,
  since the text says that the image path is a mirror image of the object path.
- Stop: the curved mirror. The text says that it separates bright and dark pixels, but does not call
  it the stop.
- The text puts the image into the plane of the light modulator, 0.76 mm from the cover glass. By
  the table it falls 0.8 mm nearer, onto the glass. The magnification and the sharpness (3
  micrometers at a numerical aperture of 0.15) are right, so the table was kept as printed.
- Two lenses in front, which light the modulator through the same lenses from the side, are in other
  tables and were left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
