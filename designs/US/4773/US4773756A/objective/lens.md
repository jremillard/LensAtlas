# Wide-angle mirror objective of an imaging spectrometer for satellites, f 31.5 mm

- lens: US4773756A/objective
- source: US4773756A
- example: Example of an embodiment, surfaces 1 to 3, in text.md
- type: camera lens, mirrors
- elements: 2
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The front part of an imaging spectrometer that looks at the ground from a satellite. A small convex
mirror sends the light back to a larger hollow mirror, which forms the image on the slit. Two
mirrors are enough for a field of 24 degrees to one side, sharp to a few thousandths of a
millimeter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- There is no glass.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 12.955.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | 93.5303 | -65.94 | mirror | stop, surface 1 in the patent |
| 2 | conic | 90.8248 | 76.019 | mirror | surface 2 in the patent |
| 3 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 5.5 |
| 2 | 0.193 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.50619 | mm | 0.07 | printed | printed with a minus sign |
| bf | image distance |  | 76.019 | mm | 0.06 | printed | spacing to the slit plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is not named. Mirror 1 has the smallest diameter (20 mm), and with the stop on it the
  spots stay below 0.01 mm up to 25 degrees.
- The image height is half of the diameter of the slit plane (25.91 mm). The light comes in beside
  the second mirror, so only one side of the field is used; the axis itself is blocked.
- The patent gives no wavelength. There are only mirrors, so it does not matter for the rays.
- CC is the conic constant K. With K - 1 the spots off the axis are 100 times larger.
- The table was read by an AI from the text of the patent and traced before it was taken.
