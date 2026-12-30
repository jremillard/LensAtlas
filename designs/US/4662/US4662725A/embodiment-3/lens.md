# Wide endoscope objective F/2.531 with an aspheric surface in front

- lens: US4662725A/embodiment-3
- source: US4662725A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.531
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
- Field: image heights up to 1.0535.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6186 | 1.49109 / 57.00 | asphere |
| 2 | 1.6347 | 0.8247 | air |  |
| 3 | 5.4807 | 0.5155 | 1.88300 / 40.76 |  |
| 4 | 2.6388 | 1.9166 | air |  |
| 5 | infinity | 0.5155 | 1.78590 / 44.18 |  |
| 6 | infinity | 0.5826 | air |  |
| 7 | -1.5709 | 1.134 | 1.80610 / 40.95 |  |
| 8 | -1.9679 | 0.0014 | air |  |
| 9 | infinity | 0.0617 | air |  |
| 10 | -7.1548 | 1.3362 | 1.58913 / 60.97 |  |
| 11 | -1.3321 | 1.2848 | 1.66998 / 39.32 |  |
| 12 | -4.6787 | 1.663 | air |  |
| 13 | 44.0027 | 1.182 | 1.80610 / 40.95 |  |
| 14 | -5.3797 | 0.1542 | air |  |
| 15 | 4.3724 | 1.9529 | 1.60311 / 60.70 |  |
| 16 | -4.3724 | 0.6167 | 1.80518 / 25.43 |  |
| 17 | 7.2658 | 2.5614 | air |  |
| 18 | infinity | 0.7195 | 1.56384 / 60.69 |  |
| 19 | infinity | 0.09835375 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | -2 | 1.3075E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- Embodiment 3 and claim 3 differ in two places: 2.6388 and 0.0617 (claim) are taken for r_4 and d_9
  in place of 2.63388 and 0.6017. Only this gives the focal length 1.
- The text gives no object distance and no field angle, only the image height. The image of a far
  object lies 0.098 behind the last surface, and that of a near object a little further back. The
  end of the bundle of glass fibers stands there.
- The table was read by an AI from the text of the patent and traced before it was taken.
