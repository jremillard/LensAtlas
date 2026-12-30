# Scanning confocal objective with two mirrors for an endoscope, example 5

- lens: US6057952A/example-5
- source: US6057952A
- example: Example 5, in text.md
- type: miniature microscope objective, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.1126
- wavelength_um: 0.68
- reading: AI

## Description

A lens of 1.4 mm size for a confocal microscope at the tip of an endoscope, by Olympus and Stanford
University. Light comes through a pinhole in the middle of a small mirror that can be tilted. A tiny
mirror on the middle of the lens sends it back to the movable mirror, and from there it goes through
the lens into the tissue. Tilting the mirror moves the spot.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is as printed, together with the Abbe number. The line is not told.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.5318 from surface 1.
- Stop: surface 2.
- Aperture: 0.4 mm diameter at the stop.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1.0055 | -1.5318 | mirror | fixed mirror on the middle of the lens |
| 2 | sphere | infinity | 1.5318 | mirror | movable mirror |
| 3 | sphere | infinity | 0 | air | stop |
| 4 | even asphere | 1.0055 | 0.4 | 1.56188/60.70 |  |
| 5 | sphere | -133.1884 | 0.55 | 1.51462/64.14 |  |
| 6 | even asphere | -1.1624 | 1.308 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A14 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -0.3191 | -1.9447E-01 | 1.0917E-01 | -2.164E-01 | 1.2528E-01 | 0 | 0 |
| 4 | -0.3191 | -1.9447E-01 | 1.0917E-01 | -2.164E-01 | 1.2528E-01 | 0 | 0 |
| 6 | 0 | 2.4212E-01 | -2.607E-02 | 0 | 0 | 2.4212E-01 | -2.607E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance from the last surface to the image |  | 1.308 | mm | 0.0052 | printed | Example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the movable mirror. Its diameter of 0.4 mm is told for example 1.
- The object point is the pinhole in the middle of the movable mirror, so it lies in the same plane
  as surface 2.
- The magnification at the top is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
