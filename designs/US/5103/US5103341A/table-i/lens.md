# Dry microscope objective 100x/0.8 for ultraviolet and visible light, table I

- lens: US5103341A/table-i
- source: US5103341A
- example: Table I, FIG. 1, in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- magnification: 100
- numerical_aperture: 0.8
- wavelength_um: 0.58756
- reading: AI

## Description

A dry microscope objective of fused silica and fluorite for wafers and other uncovered objects, by
Carl Zeiss, from the patent "UV-capable dry lens for microscopes". It works from about 240 nm to 650
nm: visible light for looking and focusing, one ultraviolet wavelength for measuring line widths.
One air space (d7, the row with 0.18 mm, in the numbering of the patent) is changed a little to
remove the spherical aberration for the wavelength in use. The first of four embodiments. It is made
for infinity and needs a tube lens of 164.6 mm (table V of the patent).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.634.
- Field: image heights up to 0.125.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.3 | 1 | 1.4339 / 95.2 | patent surface 19 |
| 2 | 4.8697 | 7.84 | air | patent surface 18 |
| 3 | infinity | 2 | 1.4339 / 95.2 | patent surface 17 |
| 4 | -3.1623 | 0.9 | 1.4585 / 67.3 | patent surface 16 |
| 5 | 4.0388 | 2.15 | 1.4339 / 95.2 | patent surface 15 |
| 6 | -12.32 | 0.1 | air | patent surface 14 |
| 7 | 10.593 | 2.3 | 1.4339 / 95.2 | patent surface 13 |
| 8 | -3.9242 | 0.9 | 1.4585 / 67.3 | patent surface 12 |
| 9 | 3.3982 | 2.1 | 1.4339 / 95.2 | patent surface 11 |
| 10 | infinity | 0.1 | air | patent surface 10 |
| 11 | 5.3088 | 1.3 | 1.4339 / 95.2 | patent surface 9 |
| 12 | 27.188 | 0.18 | air | patent surface 8 |
| 13 | 3.2081 | 2.3 | 1.4339 / 95.2 | patent surface 7 |
| 14 | -4.217 | 0.6 | 1.4585 / 67.3 | patent surface 6 |
| 15 | 3.3497 | 0.1 | air | patent surface 5 |
| 16 | 1.6312 | 0.95 | 1.4339 / 95.2 | patent surface 4 |
| 17 | 3.4974 | 0.1 | air | patent surface 3 |
| 18 | 0.7608 | 0.74 | 1.4585 / 67.3 | patent surface 2 |
| 19 | 0.9716 | 0.249 | air | patent surface 1 |

Materials are index / Abbe number. 1.4585 is fused silica (Suprasil), 1.4339 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mag_tube | magnification with a tube lens of 164.6 mm | 164.6 divided by the focal length | 100 |  | 1.5 | printed | table I and the text on the tube lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Numerical aperture: 0.80 in visible light, 0.87 in the ultraviolet.
- Magnification: printed as -100, a rounded number.
- Field: the patent speaks of a field of 25 mm in the picture. Divided by 100 this is a height of
  0.125 mm on the specimen.
- With NA 0.8 the light on the axis meets in one point within about a tenth to a fifth of a
  wavelength at 588 nm, so the table is right.
- The indices at 588 nm are printed. For other wavelengths take the usual dispersion formulas of
  fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent and traced before it was taken.
