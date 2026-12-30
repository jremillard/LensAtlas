# Small sight telescope, 1.6x

- lens: US5283689A/example-3-telescope
- source: US5283689A
- example: Example 3, in text.md
- type: telescope
- elements: 2
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The two lenses of a sight for shooting or for instruments. They form a Galilean telescope. A tiny
strong lens in the middle of the eye lens, not in this table, shows a cross on the front lens at the
same time.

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
| 1 | 16.3 | 3 | 1.491 |  |
| 2 | infinity | 7.239 | air |  |
| 3 | infinity | 3 | 1.491 |  |
| 4 | 10.2 | 15 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of the front lens |  | 33.2 | mm | 0.133 | printed | Table, text.md: objective focal length |
| f2 | focal length of the eye lens |  | -20.77 | mm | 0.0831 | printed | Table, text.md: ocular focal length |
| m | angular magnification |  | 1.6 |  | 0.08 | printed | Table, text.md: magnification |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: magnification 1.458, the light reaches the eye with -2.45 diopters.
- The eye distance is not printed. 15 mm is used here.
- The curved side of the front lens is outside and that of the eye lens faces the eye. The table
  says so only for the eye lens; the printed focal lengths do not depend on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
