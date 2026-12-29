# Collimator for a laser scanner, 15.7 mm, example 3

- lens: US6104541A/example-3
- source: US6104541A
- example: Example 3, Table 3, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.7
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens that makes the light of a laser diode parallel, for a laser printer or copier, by Fuji
Photo Optical. The laser has two light sources side by side, so the lens is sharp a little off the
axis too. The parallel light is on the side of surface 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.52 | 3.23 | 1.71700/47.9 |  |
| 2 | -39.61 | 0.97 | air |  |
| 3 | -13.31 | 5 | 1.78472/25.7 |  |
| 4 | 36.21 | 5 | 1.71300/53.9 |  |
| 5 | -16.14 | 3.33 | air |  |
| 6 | 14.17 | 3.78 | 1.71300/53.9 |  |
| 7 | -189.93 | 3.64 | air |  |
| 8 | -27.29 | 3.24 | 1.78472/25.7 |  |
| 9 | infinity | 5.327865 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.7 | mm | 0.0628 | printed | table |
| ratio_5 | focal length of the fifth lens over that of the whole lens, without sign |  | 2.27 |  | 0.06 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculation used a beam of 4.7 mm; the patent does not say how wide the beam is.
- The glass data are for the yellow d line, the laser has 790 nm. There the focal length is about 1
  % longer.
- The drawing shows the cover glass of the laser behind the lens; the table leaves it out.
- The table was read by an AI from the text of the patent and traced before it was taken.
