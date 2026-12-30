# Dry microscope objective 100x/0.8 for ultraviolet and visible light, table II

- lens: US5103341A/table-ii
- source: US5103341A
- example: Table II, FIG. 2, in text.md
- type: microscope objective
- elements: 13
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
One air space (d3 or d5, in the numbering of the patent) is changed a little to remove the spherical
aberration for the wavelength in use. The second of four embodiments. It is made for infinity and
needs a tube lens of 164.6 mm (table V of the patent).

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
| 1 | 13.3604 | 1 | 1.4339 / 95.2 | patent surface 20 |
| 2 | 6.0541 | 8.059 | air | patent surface 19 |
| 3 | -81.5481 | 1.7 | 1.4339 / 95.2 | patent surface 18 |
| 4 | -2.6543 | 0.9 | 1.4585 / 67.3 | patent surface 17 |
| 5 | 2.9203 | 1.8 | 1.4339 / 95.2 | patent surface 16 |
| 6 | -34.6749 | 0.1 | air | patent surface 15 |
| 7 | 11.686 | 1.9 | 1.4339 / 95.2 | patent surface 14 |
| 8 | -2.9163 | 0.9 | 1.4585 / 67.3 | patent surface 13 |
| 9 | 5.6431 | 2.803 | 1.4339 / 95.2 | patent surface 12 |
| 10 | -35.3889 | 0.1 | air | patent surface 11 |
| 11 | 5.2459 | 1.35 | 1.4339 / 95.2 | patent surface 10 |
| 12 | 134.258 | 0.1 | air | patent surface 9 |
| 13 | 3.2424 | 1.9 | 1.4339 / 95.2 | patent surface 8 |
| 14 | -3.4961 | 0.5 | 1.4585 / 67.3 | patent surface 7 |
| 15 | 4.6725 | 0.1 | air | patent surface 6 |
| 16 | 1.8234 | 0.8 | 1.4339 / 95.2 | patent surface 5 |
| 17 | 4.133 | 0.1 | air | patent surface 4 |
| 18 | 0.8459 | 0.79 | 1.4339 / 95.2 | patent surface 3 |
| 19 | -20.6762 | 0.3 | 1.4585 / 67.3 | patent surface 2 |
| 20 | 1.0928 | 0.137 | air | patent surface 1 |

Materials are index / Abbe number. 1.4585 is fused silica (Suprasil), 1.4339 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mag_tube | magnification with a tube lens of 164.6 mm | 164.6 divided by the focal length | 100 |  | 1.5 | printed | table II and the text on the tube lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Numerical aperture: 0.80 in visible light, 0.88 in the ultraviolet.
- Magnification: printed as -100, a rounded number.
- Field: the patent speaks of a field of 25 mm in the picture. Divided by 100 this is a height of
  0.125 mm on the specimen.
- With NA 0.8 the light on the axis meets in one point within about a tenth to a fifth of a
  wavelength at 588 nm, so the table is right.
- The indices at 588 nm are printed. For other wavelengths take the usual dispersion formulas of
  fused silica and calcium fluoride.
- Radius of patent surface 10: printed as 5.2459, taken as -5.2459. Only then the specimen is at the
  printed distance and the light meets in one point. The neighboring embodiments have a lens of the
  same shape.
- The table was read by an AI from the text of the patent and traced before it was taken.
