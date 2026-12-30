# Endoscope relay lens with rod lenses, embodiment 8

- lens: US5731916A/embodiment-8
- source: US5731916A
- example: Embodiment 8 in text.md
- type: relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.5439e+07
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens for a stiff endoscope by Olympus. Two thick rod lenses, each cemented to a thinner
lens, carry the picture on through the narrow tube at the same size. The two halves are mirror
images of each other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: 10 behind surface 4, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is the calculated image.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.7535 | 3 | 1.65016 / 39.39 | element 1 |
| 2 | 6.9922 | 24 | 1.51633 / 64.15 | element 2 |
| 3 | -6.9922 | 3 | 1.65016 / 39.39 | element 3 |
| 4 | -13.7535 | 20 | air |  |
| 5 | 13.7535 | 3 | 1.65016 / 39.39 | element 4 |
| 6 | 6.9922 | 24 | 1.51633 / 64.15 | element 5 |
| 7 | -6.9922 | 3 | 1.65016 / 39.39 | element 6 |
| 8 | -13.7535 | 10.00004 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | Embodiment 8 in text.md; an image transmitting unit with equal distances on both sides |
| image | distance of the image from the last surface |  | 10 | mm | 0.01 | printed | D1 of embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the distances D1 (object to surface 1) and D3 (half of the middle space).
- Stop: the system is symmetrical; the pupil lies in the middle of the space between the two halves.
- The table was read by an AI from the text of the patent and traced before it was taken.
