# Wide endoscope objective F/3.714 with an aspheric surface in front

- lens: US4662725A/embodiment-6
- source: US4662725A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 3.714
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.845.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8648 | 0.4533 | 1.88300 / 40.76 |  |
| 2 | 1.712 | 0.5359 | air |  |
| 3 | -261.1516 | 0.4946 | 1.49109 / 57.00 |  |
| 4 | 1.2965 | 2.2278 | air | asphere |
| 5 | 15.9398 | 0.8254 | 1.80518 / 25.43 |  |
| 6 | -2.5723 | 0.3875 | 1.56873 / 63.16 |  |
| 7 | -138.3595 | 0.2887 | air |  |
| 8 | infinity | 0.0495 | air |  |
| 9 | -5.7387 | 1.0717 | 1.58913 / 60.97 |  |
| 10 | -1.0684 | 1.0305 | 1.66998 / 39.32 |  |
| 11 | -3.7527 | 1.3339 | air |  |
| 12 | 35.2935 | 0.9481 | 1.80610 / 40.95 |  |
| 13 | -4.3149 | 0.1237 | air |  |
| 14 | 3.507 | 1.5664 | 1.60311 / 60.70 |  |
| 15 | -3.507 | 0.4946 | 1.80518 / 25.43 |  |
| 16 | 5.8277 | 2.0544 | air |  |
| 17 | infinity | 0.5771 | 1.56384 / 60.69 |  |
| 18 | infinity | -0.0250856 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -5 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The text gives no object distance and no field angle, only the image height. The image of a far
  object lies 0.025 in front of the last surface; that of a near object lies on it. The end of the
  bundle of glass fibers stands there.
- The table was read by an AI from the text of the patent and traced before it was taken.
