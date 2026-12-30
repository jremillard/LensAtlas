# Wide endoscope objective F/2.543 with an aspheric surface in front

- lens: US4662725A/embodiment-7
- source: US4662725A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.543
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
- Field: image heights up to 0.9679.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.1379 | 0.7082 | 1.88300 / 40.76 |  |
| 2 | 2.8682 | 0.9443 | air |  |
| 3 | 7.7708 | 0.661 | 1.49109 / 57.00 | asphere |
| 4 | 2.4614 | 1.1331 | air | asphere |
| 5 | 9.4429 | 0.9443 | 1.80518 / 25.43 |  |
| 6 | -9.4429 | 0.3777 | 1.77250 / 49.66 |  |
| 7 | 7.1863 | 2.644 | air |  |
| 8 | -1.2695 | 0.9443 | 1.80610 / 40.95 |  |
| 9 | -1.6981 | 0.3305 | air |  |
| 10 | infinity | 0.0567 | air |  |
| 11 | -6.5732 | 1.2276 | 1.58913 / 60.97 |  |
| 12 | -1.2238 | 1.1804 | 1.66998 / 39.32 |  |
| 13 | -4.2984 | 1.5279 | air |  |
| 14 | 40.4259 | 1.0859 | 1.80610 / 40.95 |  |
| 15 | -4.9424 | 0.1416 | air |  |
| 16 | 4.017 | 1.7941 | 1.60311 / 60.70 |  |
| 17 | -4.017 | 0.5666 | 1.80518 / 25.43 |  |
| 18 | 6.6752 | 2.3532 | air |  |
| 19 | infinity | 0.661 | 1.56384 / 60.69 |  |
| 20 | infinity | -0.07218936 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.2454E-03 | 1.5533E-04 |
| 4 | 0 | 9.5012E-03 | -2.6639E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The claim prints 0.9943 and -4.071 for d_5 and r_17. The values of the embodiment give the focal
  length 1.
- The text gives no object distance and no field angle, only the image height. The image of a far
  object lies 0.072 in front of the last surface; that of a near object lies on it. The end of the
  bundle of glass fibers stands there.
- The table was read by an AI from the text of the patent and traced before it was taken.
