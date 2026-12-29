# Flow cytometer lens 13x NA 0.94 with a glued half ball lens, design 2

- lens: US7110192B2/table-2
- source: US7110192B2
- example: Table 2, in text.md
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.94
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a flow cytometer, an instrument that measures cells one by one as they flow by in a thin
channel of water. The lens collects a very wide cone of light (numerical aperture 0.94) through the
wall of the channel and makes an enlarged picture on light sensors. The first lens is glued to the
wall. The table runs from the cell to the sensors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.125 from surface 1, in a medium 1.333 / 42.53.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.94.
- Field: object heights up to 0.07.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.458 / 50.51 | wall of the channel, silica |
| 2 | infinity | 1.9 | 1.458 / 50.51 | lens glued to the wall |
| 3 | -2 | 1.068 | air |  |
| 4 | -10 | 3 | 1.516 / 47.83 |  |
| 5 | -7.5 | 0.5 | air |  |
| 6 | -12 | 3.5 | 1.516 / 47.83 |  |
| 7 | -9.11 | 0.5 | air |  |
| 8 | -34.5 | 4 | 1.516 / 47.83 |  |
| 9 | -10.9 | 0.5 | air |  |
| 10 | 23 | 5 | 1.516 / 47.83 |  |
| 11 | -23 | 3 | 1.689 / 22.48 |  |
| 12 | -26.4 | 1.5 | air |  |
| 13 | -14.36 | 3 | 1.689 / 40.221 |  |
| 14 | 14.36 | 5.5 | 1.519 / 22.48 |  |
| 15 | -16.584 | 83.456 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, printed as "in excess of 13x" |  | -13.3 |  | 0.5 | printed | text.md |
| bf | paraxial image from the last surface of the table |  | 83.456 | mm | 1.5 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the table prints an aperture of 0.14 mm for the object. The apertures are diameters: that
  of surface 2 is just as wide as the cone of light there.
- The object lies in water, 0.125 mm in front of the wall.
- The image is far away and the object very close, so a change of the object distance by 0.005 mm
  moves the image by about 1 mm. The printed numbers allow no better check.
- The Abbe numbers of the surfaces 13 and 14 look swapped in the table (40.221 for the flint glass,
  22.48 for the crown glass). They are kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
