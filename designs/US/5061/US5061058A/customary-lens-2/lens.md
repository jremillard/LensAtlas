# Spectacle lens, 5 diopters, with 4 diopters against astigmatism

- lens: US5061058A/customary-lens-2
- source: US5061058A
- example: Paragraphs 40 to 50 in text.md
- type: single lens
- elements: 1
- surfaces: sphere, toroid
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A usual spectacle lens for a farsighted eye with astigmatism. It has a power of 5 diopters in one
direction and 9 in the other. The front face is a toroid, the face to the eye a sphere. The patent,
by Rodenstock, compares it with new lenses of the same power that do the work with glass whose index
changes from the middle to the edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. The patent calls the face
  barrel-shaped: the curve in the XZ plane, with the longer radius, is turned about an axis parallel
  to x.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 51.3196, x: 78.5928 | 10.43 | 1.525 | element 1 |
| 2 | sphere | 262.5 | 200 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fvx | distance from the last surface to the focus | x direction | 200 | mm | 0.2 | printed | Paragraphs 40 to 50 in text.md |
| fvy | distance from the last surface to the focus | y direction | 111.111 | mm | 0.15 | printed | Paragraphs 40 to 50 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power of each face, (n - 1) / radius: 6.68 and 10.23 diopters in front,
  -2.00 behind. The radii are calculated from that.
- Expected results: a spherical correction of 5.0 diopters and a cylindrical one of 4 means 5
  diopters in x and 9 in y, measured from the face at the eye. The distances are 1000 mm divided by
  that. The lens gives them within 0.01 diopters.
- The lens is 66 mm wide. Its edge is 0.50 mm thick at the thinnest and 5.25 mm at the thickest
  place.
- The new lenses of the patent are not in the atlas: their index changes along one direction only,
  n(y) = n0 + n2 y², and the format has no table for that yet.
- The last thickness is the focus of the x direction.
- The table was read by an AI from the text of the patent and traced before it was taken.
