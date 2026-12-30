# Ball lens of one glass, 14.68 mm

- lens: US5004328A/example-10
- source: US5004328A
- example: Numerical Example 10 in text.md
- type: ball lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.6837
- wavelength_um: 0.5876
- reading: AI

## Description

A plain ball of glass by Canon Kabushiki Kaisha with a curved image sensor behind it, from the
patent "Spherical lens and imaging device using the same". The focal length is 14.68 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 20 behind surface 1, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 3, sphere with the radius -14.68373.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 20 | 1.51633 | element 1 |
| 2 | -10 | 4.68373 | air |  |
| 3 | -14.68373 |  |  | image |

Materials are the refractive index; no Abbe number is printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.68373 | mm | 0.0587 | printed | Numerical Example 10 in text.md |
| bf | paraxial image distance from the last surface |  | 4.68373 | mm | 0.0441 | printed | Numerical Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a ball with the radius 10.
- Stop: the text puts the diaphragm on a plane through the centre of the ball.
- The lens has no axis of its own: every direction is treated alike. The image lies on a sphere
  around the same centre with the focal length as its radius.
- Numerical example 15 is the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
