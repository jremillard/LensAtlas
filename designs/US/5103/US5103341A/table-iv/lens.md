# Dry microscope objective 100x/0.8 for ultraviolet and visible light, table IV

- lens: US5103341A/table-iv
- source: US5103341A
- example: Table IV, FIG. 4, in text.md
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
One air space (d2 or d4, in the numbering of the patent) is changed a little to remove the spherical
aberration for the wavelength in use. The fourth of four embodiments. It is made for infinity and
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
| 1 | 22.4723 | 1.2 | 1.4585 / 67.3 | patent surface 20 |
| 2 | -13.8695 | 0.9 | 1.4339 / 95.2 | patent surface 19 |
| 3 | 9.2679 | 19.82 | air | patent surface 18 |
| 4 | infinity | 1 | 1.4585 / 67.3 | patent surface 17 |
| 5 | 2.9506 | 3.8 | 1.4339 / 95.2 | patent surface 16 |
| 6 | -2.7743 | 0.9 | 1.4585 / 67.3 | patent surface 15 |
| 7 | -37.1443 | 2.056 | air | patent surface 14 |
| 8 | 12.9361 | 1.8 | 1.4339 / 95.2 | patent surface 13 |
| 9 | -4.145 | 0.9 | 1.4585 / 67.3 | patent surface 12 |
| 10 | 3.3799 | 1.9 | 1.4339 / 95.2 | patent surface 11 |
| 11 | -68.5668 | 0.1 | air | patent surface 10 |
| 12 | 5.1074 | 1.3 | 1.4339 / 95.2 | patent surface 9 |
| 13 | 49.0796 | 0.1 | air | patent surface 8 |
| 14 | 3.0358 | 2.05 | 1.4339 / 95.2 | patent surface 7 |
| 15 | -4.0231 | 0.6 | 1.4585 / 67.3 | patent surface 6 |
| 16 | 3.4445 | 0.1 | air | patent surface 5 |
| 17 | 1.77 | 0.85 | 1.4339 / 95.2 | patent surface 4 |
| 18 | 3.4588 | 0.1 | air | patent surface 3 |
| 19 | 0.7741 | 0.937 | 1.4585 / 67.3 | patent surface 2 |
| 20 | 0.8233 | 0.14 | air | patent surface 1 |

Materials are index / Abbe number. 1.4585 is fused silica (Suprasil), 1.4339 is fluorite.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mag_tube | magnification with a tube lens of 164.6 mm | 164.6 divided by the focal length | 100 |  | 1.5 | printed | table IV and the text on the tube lens |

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
