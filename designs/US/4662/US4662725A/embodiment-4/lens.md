# Wide endoscope objective F/2.561 with an aspheric surface in front

- lens: US4662725A/embodiment-4
- source: US4662725A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.561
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.02705.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.014 | 0.7515 | 1.88300 / 40.76 |  |
| 2 | 3.9221 | 0.8617 | air |  |
| 3 | 5.511 | 0.7014 | 1.49109 / 57.00 |  |
| 4 | 1.5917 | 1.0521 | air | asphere |
| 5 | 4.008 | 1.1022 | 1.80518 / 25.43 |  |
| 6 | -10018.998 | 0.4008 | 1.77250 / 49.66 |  |
| 7 | 3.0749 | 3.3019 | air |  |
| 8 | -1.4028 | 1.002 | 1.80610 / 40.95 |  |
| 9 | -1.8511 | 0.3507 | air |  |
| 10 | infinity | 0.0601 | air |  |
| 11 | -6.9749 | 1.3026 | 1.58913 / 60.97 |  |
| 12 | -1.2986 | 1.2525 | 1.66998 / 39.32 |  |
| 13 | -4.5611 | 1.6212 | air |  |
| 14 | 42.8966 | 1.1523 | 1.80610 / 40.95 |  |
| 15 | -5.2445 | 0.1503 | air |  |
| 16 | 4.2625 | 1.9038 | 1.60311 / 60.70 |  |
| 17 | -4.2625 | 0.6012 | 1.80518 / 25.43 |  |
| 18 | 7.0831 | 2.497 | air |  |
| 19 | infinity | 0.7014 | 1.56384 / 60.69 |  |
| 20 | infinity | 0.03561147 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -1 | -1.3727E-03 | 2.5809E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The text prints d_16 = 1.0938 in the embodiment and 1.9038 in the claim. Only 1.9038 gives the
  focal length 1.
- The text gives no object distance and no field angle, only the image height. The image of a far
  object lies 0.036 behind the last surface, and that of a near object a little further back. The
  end of the bundle of glass fibers stands there.
- The table was read by an AI from the text of the patent and traced before it was taken.
