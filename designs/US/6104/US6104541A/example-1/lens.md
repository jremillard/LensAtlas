# Collimator for a laser scanner, 15.7 mm, example 1

- lens: US6104541A/example-1
- source: US6104541A
- example: Example 1, Table 1, in text.md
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
| 1 | 18.45 | 3.32 | 1.71700/47.9 |  |
| 2 | -109.3 | 1.18 | air |  |
| 3 | -15.99 | 5 | 1.78472/25.7 |  |
| 4 | 25.95 | 5 | 1.71300/53.9 |  |
| 5 | -18.16 | 2.83 | air |  |
| 6 | 13.46 | 3.89 | 1.71300/53.9 |  |
| 7 | -88.94 | 3.05 | air |  |
| 8 | -18.07 | 3.91 | 1.78472/25.7 |  |
| 9 | infinity | 3.437407 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.7 | mm | 0.0628 | printed | table |
| ratio_5 | focal length of the fifth lens over that of the whole lens, without sign |  | 1.5 |  | 0.06 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculation used a beam of 4.7 mm; the patent does not say how wide the beam is.
- The glass data are for the yellow d line, the laser has 790 nm. There the focal length is about 1
  % longer.
- The drawing shows the cover glass of the laser behind the lens; the table leaves it out.
- The table was read by an AI from the text of the patent and traced before it was taken.
