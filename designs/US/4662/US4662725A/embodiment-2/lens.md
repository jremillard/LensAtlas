# Wide endoscope objective F/2.588 with an aspheric surface in front

- lens: US4662725A/embodiment-2
- source: US4662725A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.588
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.0219.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.4865 | 0.5982 | 1.88300 / 40.76 |  |
| 2 | 2.0438 | 0.5483 | air |  |
| 3 | infinity | 1.1066 | 1.49109 / 57.00 | asphere |
| 4 | 1.0614 | 1.7035 | air |  |
| 5 | 1.7151 | 0.2157 | 1.78590 / 44.18 |  |
| 6 | 1.4071 | 0.6995 | air |  |
| 7 | -1.5783 | 0.5555 | 1.80610 / 40.95 |  |
| 8 | -1.4248 | 0.0014 | air |  |
| 9 | infinity | 0.0598 | air |  |
| 10 | -6.9401 | 1.2961 | 1.58913 / 60.97 |  |
| 11 | -1.2921 | 1.2462 | 1.66998 / 39.32 |  |
| 12 | -4.5383 | 1.6131 | air |  |
| 13 | 42.6826 | 1.1465 | 1.80610 / 40.95 |  |
| 14 | -5.2183 | 0.1495 | air |  |
| 15 | 4.2412 | 1.8943 | 1.60311 / 60.70 |  |
| 16 | -4.2412 | 0.5982 | 1.80518 / 25.43 |  |
| 17 | 7.0478 | 2.4845 | air |  |
| 18 | infinity | 0.6979 | 1.56384 / 60.69 |  |
| 19 | infinity | 0.2364545 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 3 | -2 | 1.6225E-02 | 5.0809E-02 | 3.4471E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The claim prints 1.7161, -4.5483 and 43.6826 for r_5, r_12 and r_13. The values of the embodiment
  give the focal length better.
- The text gives no object distance and no field angle, only the image height. The image of a far
  object lies 0.236 behind the last surface, and that of a near object a little further back. The
  end of the bundle of glass fibers stands there.
- The table was read by an AI from the text of the patent and traced before it was taken.
