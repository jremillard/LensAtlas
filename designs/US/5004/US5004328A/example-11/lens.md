# Ball lens of one glass with the image on its back, 10 mm

- lens: US5004328A/example-11
- source: US5004328A
- example: Numerical Example 11 in text.md
- type: ball lens
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A plain ball of glass by Canon Kabushiki Kaisha with the index 2, from the patent "Spherical lens
and imaging device using the same". The image lies on the back of the ball, where a curved sensor
touches it. The focal length is 10 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 20 behind surface 1, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 3, sphere with the radius -10.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 20 | 2 | element 1 |
| 2 | -10 | 0 | air |  |
| 3 | -10 |  |  | image |

Materials are the refractive index; no Abbe number is printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Numerical Example 11 in text.md |
| bf | paraxial image distance from the last surface |  | 0 | mm | 0.03 | printed | Numerical Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a ball with the radius 10.
- Stop: the text puts the diaphragm on a plane through the centre of the ball.
- The lens has no axis of its own: every direction is treated alike. The image lies on a sphere
  around the same centre with the focal length as its radius.
- Numerical example 16 is the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
