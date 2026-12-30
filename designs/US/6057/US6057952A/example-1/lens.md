# Scanning confocal objective with two mirrors for an endoscope, example 1

- lens: US6057952A/example-1
- source: US6057952A
- example: Example 1, in text.md
- type: miniature microscope objective, mirrors
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.1348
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
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1.4739 | -1.5318 | mirror | fixed mirror on the middle of the lens |
| 2 | sphere | infinity | 1.5318 | mirror | movable mirror |
| 3 | sphere | infinity | 0 | air | stop |
| 4 | even asphere | 1.4739 | 0.8194 | 1.77862/25.76 |  |
| 5 | sphere | -1.6071 | 1.31 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.2798 | -1.8457E-01 | 3.6371E-02 | -1.8244E-01 | 2.4773E-01 |
| 4 | -0.2798 | -1.8457E-01 | 3.6371E-02 | -1.8244E-01 | 2.4773E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance from the last surface to the image |  | 1.31 | mm | 0.0052 | printed | Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 5: the patent prints the radius 1.6071. With it the light leaves the lens spreading. With
  -1.6071 the focal length is 1.118 mm (text: 1.11) and the image lies at the printed distance.
- Stop: the movable mirror. Its diameter is in the text (0.4 mm).
- The object point is the pinhole in the middle of the movable mirror, so it lies in the same plane
  as surface 2.
- The magnification at the top is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
