# Panorama lens with two mirrors inside glass, for a 1/2" chip, example 4

- lens: US6597520B2/table-4
- source: US6597520B2
- example: Table 4, in text.md
- type: mirror camera lens
- elements: 11
- surfaces: sphere, mirror
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that sees all around, from 20 degrees above to 60 degrees below the horizon or so. The light
enters a glass body from the side, meets two mirrors in the glass, and a group of small lenses makes
a ring-shaped picture on a chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it.
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 16.088826 | 2.26662 | 1.59048 | styre |
| 2 | sphere | infinity | 4.912728 | 1.59048 | styre |
| 3 | sphere | 13.817131 | -4.912728 | mirror | mirror |
| 4 | sphere | -4.358388 | -3.580382 | 1.49176 | acryl |
| 5 | sphere | -19.606938 | 3.580382 | mirror | mirror |
| 6 | sphere | -4.358388 | 4.912728 | 1.59048 | styre |
| 7 | sphere | 13.817131 | 0.629899 | air |  |
| 8 | sphere | 5.115189 | 0.75 | 1.59048 | styre |
| 9 | sphere | -7.710574 | 0.1 | air |  |
| 10 | sphere | 1.434568 | 0.734555 | 1.7432 | S-LAM60 |
| 11 | sphere | -3.10159 | 0.28 | 1.80518 | S-TIH6 |
| 12 | sphere | 1.991805 | 0.075351 | air |  |
| 13 | sphere | infinity | 1.314989 | air | stop |
| 14 | sphere | -0.722183 | 1.295103 | 1.49176 | acryl |
| 15 | sphere | -1.841323 | 0.213029 | air |  |
| 16 | sphere | infinity | 1 | 1.5168 | BK7 |
| 17 | sphere | infinity | 0.5 | air |  |
| 18 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface |  | 0.5 | mm | 0.4 | printed | Table 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays through the middle of the stop come from the side of the glass body, so this lens can not be
  tested on its axis alone. The picture is a ring for directions from 30 to 110 degrees from the
  axis; its middle stays dark. Traced: at 50 degrees the height is 1.19 mm and the focus is off by t
  0.1471 s 0.1685; at 90 degrees the height is 2.06 mm and the focus is off by t 0.0433 s 0.0762; at
  110 degrees the height is 1.64 mm and the focus is off by t 0.0961 s 0.1292. t is the distance of
  the focus from the picture plane in the plane of the axis, s across it, in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
