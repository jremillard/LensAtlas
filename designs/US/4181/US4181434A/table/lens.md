# Telescope lens of an Abbe refractometer

- lens: US4181434A/table
- source: US4181434A
- example: Table, in text.md
- type: telescope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The lens in an instrument by American Optical that measures the index of a liquid. It throws the
edge between light and dark onto a scale. In front of it stands a prism of three glasses that takes
away the color; it is left out here. The single hollow lens can be pushed sideways to set the scale
right.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.23 | 3 | 1.51680 / 64.17 |  |
| 2 | -14.816 | 3 | 1.648131 / 33.84 |  |
| 3 | -39.051 | 11.6 | air |  |
| 4 | -25.713 | 2.1 | 1.5168 / 64.17 |  |
| 5 | 25.713 | 46.33 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | light from infinity | 46.33 | mm | 0.4 | printed | table, S3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the prism as surfaces 1 to 4 and the lenses as 5 to 9. Surface n here is n + 4
  there.
- The patent marks radii with a minus sign in the other way round, so all signs are turned here.
  Then the first lens is double convex, as the text says, and the focus fits: 46.02 mm calculated,
  46.33 printed.
- Stop: not named. Surface 1 is the first one of the lenses.
- Focal length: not printed; the table gives 89.7 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
