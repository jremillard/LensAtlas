# Wide endoscope objective F/2.617 with an aspheric surface in front

- lens: US4662725A/embodiment-9
- source: US4662725A
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.617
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.0312.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.8295 | 0.8048 | 1.88300 / 40.76 |  |
| 2 | 18.1087 | 0.1006 | air |  |
| 3 | 6.3299 | 0.6036 | 1.80610 / 40.95 | asphere |
| 4 | 2.4397 | 0.9054 | air |  |
| 5 | 9.6935 | 0.4024 | 1.88300 / 40.76 |  |
| 6 | 1.828 | 2.4161 | air |  |
| 7 | 50.2371 | 0.5505 | 1.78590 / 44.18 |  |
| 8 | 24.9036 | 0.5712 | air |  |
| 9 | -1.9359 | 1.1101 | 1.80610 / 40.95 |  |
| 10 | -2.2035 | 0.3521 | air |  |
| 11 | infinity | 0.0604 | air |  |
| 12 | -7.003 | 1.3078 | 1.58913 / 60.97 |  |
| 13 | -1.3038 | 1.2575 | 1.66998 / 39.32 |  |
| 14 | -4.5795 | 1.6278 | air |  |
| 15 | 43.0694 | 1.1569 | 1.80610 / 40.95 |  |
| 16 | -5.2656 | 0.1509 | air |  |
| 17 | 4.2797 | 1.9115 | 1.60311 / 60.70 |  |
| 18 | -4.2797 | 0.6036 | 1.80518 / 25.43 |  |
| 19 | 7.1117 | 2.507 | air |  |
| 20 | infinity | 0.7042 | 1.56384 / 60.69 |  |
| 21 | infinity | 0.1032126 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 8.6037E-03 | -3.8814E-04 | -2.7509E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The text gives no object distance and no field angle, only the image height. The image of a far
  object lies 0.103 behind the last surface, and that of a near object a little further back. The
  end of the bundle of glass fibers stands there.
- The table was read by an AI from the text of the patent and traced before it was taken.
