# Wide endoscope objective F/2.581 with an aspheric surface in front

- lens: US4662725A/embodiment-8
- source: US4662725A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.581
- wavelength_um: 0.5876
- reading: AI

## Description

A wide lens for the tip of an endoscope. An aspheric surface in front of the stop takes away much of
the barrel distortion. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.024.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.3716 | 0.7992 | 1.88300 / 40.76 |  |
| 2 | 17.982 | 0.0999 | air |  |
| 3 | 12.0112 | 0.6993 | 1.49109 / 57.00 | asphere |
| 4 | 4.995 | 0.3996 | 1.80610 / 40.95 |  |
| 5 | 2.4975 | 0.7992 | air |  |
| 6 | 19.2639 | 0.3996 | 1.88300 / 40.76 |  |
| 7 | 1.9643 | 2.3429 | air |  |
| 8 | 15.5038 | 0.5455 | 1.78590 / 44.18 |  |
| 9 | -84.2272 | 0.5669 | air |  |
| 10 | -1.92 | 1.0992 | 1.80610 / 40.95 |  |
| 11 | -2.3493 | 0.3497 | air |  |
| 12 | infinity | 0.0599 | air |  |
| 13 | -6.954 | 1.2987 | 1.58913 / 60.97 |  |
| 14 | -1.2947 | 1.2488 | 1.66998 / 39.32 |  |
| 15 | -4.5475 | 1.6164 | air |  |
| 16 | 42.7682 | 1.1489 | 1.80610 / 40.95 |  |
| 17 | -5.2288 | 0.1499 | air |  |
| 18 | 4.2498 | 1.8981 | 1.60311 / 60.70 |  |
| 19 | -4.2498 | 0.5994 | 1.80518 / 25.43 |  |
| 20 | 7.0619 | 2.4895 | air |  |
| 21 | infinity | 0.6993 | 1.56384 / 60.69 |  |
| 22 | infinity | 0.08419248 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 9.2329E-03 | -2.2743E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The text prints r_6 = -19.2639 in the embodiment and +19.2639 in the claim. Only the plus sign
  gives the focal length 1.
- The text gives no object distance and no field angle, only the image height. The image of a far
  object lies 0.084 behind the last surface, and that of a near object a little further back. The
  end of the bundle of glass fibers stands there.
- The table was read by an AI from the text of the patent and traced before it was taken.
