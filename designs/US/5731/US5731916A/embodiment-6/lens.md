# Endoscope relay lens with rod lenses, embodiment 6

- lens: US5731916A/embodiment-6
- source: US5731916A
- example: Embodiment 6 in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3176.1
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
- Stop: 5 behind surface 3, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is the calculated image.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.4681 | 31 | 1.51633 / 64.15 | element 1 |
| 2 | -7.3443 | 4 | 1.66446 / 35.81 | element 2 |
| 3 | -15.4535 | 10 | air |  |
| 4 | 15.4535 | 4 | 1.66446 / 35.81 | element 3 |
| 5 | 7.3443 | 31 | 1.51633 / 64.15 | element 4 |
| 6 | -14.4681 | 10.00012 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | Embodiment 6 in text.md; an image transmitting unit with equal distances on both sides |
| image | distance of the image from the last surface |  | 10 | mm | 0.01 | printed | D1 of embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the distances D1 (object to surface 1) and D3 (half of the middle space).
- The table prints d3 = -10.0000. The minus sign is a misprint; D3 is printed as 5.0000, half of 10.
- The table prints 1.66466 for n2 and 1.66446 for n3. The lens is symmetrical and the glass is the
  same, so 1.66446 is used for both.
- Stop: the system is symmetrical; the pupil lies in the middle of the space between the two halves.
- The table was read by an AI from the text of the patent and traced before it was taken.
