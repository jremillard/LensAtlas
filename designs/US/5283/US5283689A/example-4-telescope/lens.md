# Small sight telescope, 0.8x

- lens: US5283689A/example-4-telescope
- source: US5283689A
- example: Example 4, in text.md
- type: afocal telescope
- elements: 2
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The two lenses of a sight for shooting or for instruments. They form a Galilean telescope turned
round, which shows things smaller. A tiny strong lens in the middle of the eye lens, not in this
table, shows a cross on the front lens at the same time.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- No image: the light leaves the eye lens nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15 | 3 | 1.491 |  |
| 2 | infinity | 7.5 | air |  |
| 3 | infinity | 3 | 1.491 |  |
| 4 | -18.8 | 15 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of the front lens |  | -30.55 | mm | 0.122 | printed | Table, text.md: objective focal length |
| f2 | focal length of the eye lens |  | 38.3 | mm | 0.153 | printed | Table, text.md: ocular focal length |
| m | angular magnification |  | 0.8 |  | 0.04 | printed | Table, text.md: magnification |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: magnification 0.753, the light reaches the eye with +2.44 diopters.
- The eye distance is not printed. 15 mm is used here.
- The curved side of the front lens is outside and that of the eye lens faces the eye. The table
  says so only for the eye lens; the printed focal lengths do not depend on it.
- The table calls the front lens of example 4 concave but prints its focal length without a minus
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
