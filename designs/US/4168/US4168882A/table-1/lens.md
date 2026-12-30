# Rod lens relay for an endoscope, magnification 1

- lens: US4168882A/table-1
- source: US4168882A
- example: Table I, in text.md
- type: relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A relay of long glass rods that carries the picture along the thin tube of an endoscope, by H. H.
Hopkins, who invented the rod lens endoscope. Five such groups follow each other in one tube. The
new part is the lens of air between two hollow ends in the middle. It flattens the field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 6.7906 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.752 | 28.179 | 1.5168/64.17 | rod lens 10 |
| 2 | -5.36 | 0.248 | 1.68893/31.18 |  |
| 3 | -9.528 | 0.312 | air |  |
| 4 | 5.87 | 4.327 | 1.5168/64.17 | rod lens 14 |
| 5 | 4.075 | 0.512 | air | air lens |
| 6 | -4.075 | 4.327 | 1.5168/64.17 | rod lens 15 |
| 7 | -5.87 | 0.312 | air |  |
| 8 | 9.528 | 0.248 | 1.68893/31.18 |  |
| 9 | 5.36 | 28.179 | 1.5168/64.17 | rod lens 11 |
| 10 | -12.752 | 6.7907 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text.md, claims: unit magnification |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances of object and image are not printed. They were calculated for the same distance on
  both sides, as the group is symmetrical: 6.7906 mm. The magnification is then -1.000.
- Misprint: the thickness of the second meniscus is printed 1.248. The first one, its mirror image,
  has .248.
- The table was read by an AI from the text of the patent and traced before it was taken.
