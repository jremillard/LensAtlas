# Wide endoscope objective F/2.544 with an aspheric surface in front

- lens: US4662725A/embodiment-1
- source: US4662725A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.544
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
- Field: image heights up to 0.97436.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.1789 | 0.7129 | 1.8830 / 40.76 |  |
| 2 | 3.811 | 0.5704 | air |  |
| 3 | 16.0271 | 0.6654 | 1.49109 / 57.00 | asphere |
| 4 | 2.2192 | 1.1407 | air |  |
| 5 | 9.506 | 0.9506 | 1.80518 / 25.43 |  |
| 6 | -9.5066 | 0.3802 | 1.77250 / 49.66 |  |
| 7 | 4.3058 | 2.6617 | air |  |
| 8 | -1.3401 | 0.9506 | 1.80610 / 40.95 |  |
| 9 | -1.73 | 0.3327 | air |  |
| 10 | infinity | 0.057 | air |  |
| 11 | -6.6171 | 1.2358 | 1.58913 / 60.97 |  |
| 12 | -1.232 | 1.1882 | 1.66998 / 39.32 |  |
| 13 | -4.3271 | 1.5381 | air |  |
| 14 | 40.6961 | 1.0932 | 1.80610 / 40.95 |  |
| 15 | -4.9754 | 0.1426 | air |  |
| 16 | 4.0439 | 1.8061 | 1.60311 / 60.70 |  |
| 17 | -4.0439 | 0.5704 | 1.80518 / 25.43 |  |
| 18 | 6.7198 | 2.3698 | air |  |
| 19 | infinity | 0.6654 | 1.56384 / 60.69 |  |
| 20 | infinity | -0.02389899 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 7.0488E-03 | 1.7289E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The claim prints 2.3689 for d_18 and -9.506 for r_6; the difference does not matter.
- The text gives no object distance and no field angle, only the image height. The image of a far
  object lies 0.024 in front of the last surface; that of a near object lies on it. The end of the
  bundle of glass fibers stands there.
- The table was read by an AI from the text of the patent and traced before it was taken.
