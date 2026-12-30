# Endoscope relay lens with rod lenses, embodiment 4

- lens: US5731916A/embodiment-4
- source: US5731916A
- example: Embodiment 4 in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3933.2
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
- Stop: 1.5 behind surface 3, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is the calculated image.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.7643 | 36.5 | 1.62004 / 36.25 | element 1 |
| 2 | 11.0094 | 2 | 1.54739 / 53.55 | element 2 |
| 3 | -17.6908 | 3 | air |  |
| 4 | 17.6908 | 2 | 1.54739 / 53.55 | element 3 |
| 5 | -11.0094 | 36.5 | 1.62004 / 36.25 | element 4 |
| 6 | -15.7643 | 10.00003 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | Embodiment 4 in text.md; an image transmitting unit with equal distances on both sides |
| image | distance of the image from the last surface |  | 10 | mm | 0.01 | printed | D1 of embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the distances D1 (object to surface 1) and D3 (half of the middle space).
- Stop: the system is symmetrical; the pupil lies in the middle of the space between the two halves.
- The table was read by an AI from the text of the patent and traced before it was taken.
