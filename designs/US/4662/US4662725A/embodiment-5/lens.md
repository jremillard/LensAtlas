# Wide endoscope objective F/2.374 with an aspheric surface in front

- lens: US4662725A/embodiment-5
- source: US4662725A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.374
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
- Field: image heights up to 1.1057.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5512 | 0.8091 | 1.88300 / 40.76 |  |
| 2 | 4.2225 | 0.9277 | air |  |
| 3 | 5.9331 | 0.7551 | 1.49109 / 57.00 |  |
| 4 | 1.7136 | 1.1327 | air | asphere |
| 5 | 4.315 | 1.1866 | 1.80518 / 25.43 |  |
| 6 | -10786.4078 | 0.4315 | 1.77250 / 49.66 |  |
| 7 | 3.3104 | 3.5548 | air |  |
| 8 | -1.5102 | 1.0787 | 1.80610 / 40.95 |  |
| 9 | -1.9929 | 0.3776 | air |  |
| 10 | infinity | 0.7704 | 1.51633 / 64.15 |  |
| 11 | infinity | 1.541 | air |  |
| 12 | -23.212 | 0.6164 | 1.78472 / 25.71 |  |
| 13 | 7.7327 | 1.541 | 1.69680 / 55.52 |  |
| 14 | -4.6245 | 0.3082 | air |  |
| 15 | 5.0791 | 2.0032 | 1.58913 / 60.97 |  |
| 16 | -3.6013 | 0.6164 | 1.78472 / 25.71 |  |
| 17 | -7.7928 | 3.618507 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -1 | -1.1001E-03 | 1.7844E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The text gives no object distance and no field angle, only the image height.
- The table was read by an AI from the text of the patent and traced before it was taken.
