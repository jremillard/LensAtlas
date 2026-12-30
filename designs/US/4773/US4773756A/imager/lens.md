# Mirror imager and collimator of an imaging spectrometer for satellites, f 90 mm

- lens: US4773756A/imager
- source: US4773756A
- example: Example of an embodiment, surfaces 6 to 8, in text.md
- type: camera lens, mirrors
- elements: 2
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The back part of an imaging spectrometer for satellites. The same two mirrors work twice: they make
the light of the slit parallel for the grating, and they focus the spectrum that comes back from it.
This is the way back, from the grating to the picture.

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
- Field: image heights up to 21.68.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | air | stop, grating |
| 2 | conic | 267.2153 | -188.931 | mirror | surface 7 in the patent |
| 3 | conic | 259.4841 | 217.154 | mirror | surface 8 in the patent |
| 4 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | 5.5 |
| 3 | 0.193 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | absolute value | 90 | mm | 0.3 | printed | focal length F' of the collimator/imager |
| bf | image distance |  | 217.154 | mm | 0.3 | printed | last spacing |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The grating is taken as a flat mirror, so the light starts at it. In the patent the grating is
  tilted by 24 degrees and shifted by 70 mm, and the axis of the mirrors is shifted by 21.68 mm
  against the axis of the objective.
- The image height is this shift: the slit lies 21.68 mm beside the axis of the mirrors.
- The light leaves the grating against z in the patent; here z was turned around, which changes the
  signs of all numbers of the table together.
- The way there, from the slit (217.28 in front of surface 4) to the grating, has the same mirrors
  in the other order.
- The patent gives no wavelength. There are only mirrors, so it does not matter for the rays.
- The table was read by an AI from the text of the patent and traced before it was taken.
