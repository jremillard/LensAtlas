# Simple camera lens, 1 element, 36 mm

- lens: US5027144A/second-main
- source: US5027144A
- example: Second lens body, main lens L1'
- type: camera lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.0
- wavelength_um: 0.5876
- reading: AI

## Description

A single plastic meniscus for a very simple camera. Two such lenses sit side by side in one plastic
plate, and turning the plate changes from the standard lens to the one for close objects. This is
the standard one. From the patent "Lens changer for cameras".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/8 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.205 | 1.6 | 1.492 / 57.8 | plastic |
| 2 | 6.623 | 32.35 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | text behind the small table |
| bf | back focal length |  | 32.35 | mm | 0.129 | printed | text behind the small table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is behind the lens, says the text, but not how far.
- The table was read by an AI from the text of the patent and traced before it was taken.
