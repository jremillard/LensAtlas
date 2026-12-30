# Objective for recording on optical discs, NA 0.60

- lens: US4431275A/embodiment-6
- source: US4431275A
- example: Embodiment 6, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Writes and reads an optical disc with light of two colors. Three cemented lenses correct the color,
a strong single lens gives the short focal length. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.2.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5408 | 0.6248 | 1.56873 / 63.16 |  |
| 2 | -0.9948 | 0.2232 | 1.78472 / 25.68 |  |
| 3 | 1.0369 | 0.6276 | 1.83481 / 42.72 |  |
| 4 | -3.1218 | 0.0279 | air |  |
| 5 | 0.8076 | 0.4128 | 1.883 / 40.76 |  |
| 6 | 2.0642 | 0.593 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0075 | printed | table (f) |
| bf | distance from the last surface to the image |  | 0.593 | mm | 0.0025 | printed | table (WD') |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The printed distance WD' is that of the focus in air, without the cover of the disc. The cover is
  0.3347 thick with index 1.49388.
- The indexes are those of the d line, but the lens is for the red and infrared light of a laser. So
  the focal length comes out 0.4 to 0.7 % short with the printed indexes, and that of the last lens
  (printed 1.327) 2 % short.
- The table prints 1.82026 / 42.72 for the third lens. The glass with this Abbe number has 1.83481
  in the other tables. With it the focal length and the distance of the focus come out like those of
  the other embodiments, with 1.82026 the focus lies 3 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
