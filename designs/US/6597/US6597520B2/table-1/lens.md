# Panorama lens with two mirrors inside glass, for a 2/3" chip, example 1

- lens: US6597520B2/table-1
- source: US6597520B2
- example: Table 1, in text.md
- type: mirror camera lens
- elements: 12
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
- Stop: surface 14.
- Aperture: not given in the text. No expected value depends on it.
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 15.390623 | 2.358848 | 1.883 | S-LAH58 |
| 2 | sphere | infinity | 4.056893 | 1.883 | S-LAH58 |
| 3 | sphere | 13.481452 | -4.056893 | mirror | mirror |
| 4 | sphere | -6.072127 | -5.822116 | 1.43875 | S-FPL53 |
| 5 | sphere | 309.080513 | 5.822116 | mirror | mirror |
| 6 | sphere | -6.072127 | 4.056893 | 1.883 | S-LAH58 |
| 7 | sphere | 13.481452 | 0 | air |  |
| 8 | sphere | 13.481452 | 0.5 | 1.497 | S-FPL51 |
| 9 | sphere | 5.621376 | 1.267815 | 1.78472 | S-TIH11 |
| 10 | sphere | -7.693857 | 0.043 | air |  |
| 11 | sphere | 1.964969 | 1 | 1.755 | S-YGH51 |
| 12 | sphere | -3.523882 | 0.39 | 1.80809 | S-NPH1 |
| 13 | sphere | 2.625178 | 0.113989 | air |  |
| 14 | sphere | infinity | 1.760425 | air | stop |
| 15 | sphere | -0.986432 | 1.06735 | 1.497 | S-FPL51 |
| 16 | sphere | -1.741826 | 1.524088 | air |  |
| 17 | sphere | infinity | 1 | 1.5168 | BK7 |
| 18 | sphere | infinity | 0.5 | air |  |
| 19 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface |  | 0.5 | mm | 0.4 | printed | Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays through the middle of the stop come from the side of the glass body, so this lens can not be
  tested on its axis alone. The picture is a ring for directions from 30 to 110 degrees from the
  axis; its middle stays dark. Traced: at 50 degrees the height is 1.65 mm and the focus is off by t
  0.1372 s 0.1801; at 90 degrees the height is 2.82 mm and the focus is off by t 0.0264 s 0.0605; at
  110 degrees the height is 2.26 mm and the focus is off by t 0.0769 s 0.1335. t is the distance of
  the focus from the picture plane in the plane of the axis, s across it, in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
