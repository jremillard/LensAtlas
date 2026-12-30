# Scanning confocal objective with two mirrors for an endoscope, example 6

- lens: US6057952A/example-6
- source: US6057952A
- example: Example 6, in text.md
- type: miniature microscope objective, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.1021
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
| 1 | even asphere | 0.8727 | -1.5318 | mirror | fixed mirror on the middle of the lens |
| 2 | sphere | infinity | 1.5318 | mirror | movable mirror |
| 3 | sphere | infinity | 0 | air | stop |
| 4 | even asphere | 0.8727 | 0.6066 | 1.56188/60.70 |  |
| 5 | sphere | -1.3165 | 0.4428 | 1.77862/25.76 |  |
| 6 | even asphere | -1.4704 | 1.2721 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.1391 | -1.4486E-01 | 7.8087E-02 | 2.2988E-03 | 0 |
| 4 | -0.1391 | -1.4486E-01 | 7.8087E-02 | 2.2988E-03 | 0 |
| 6 | -3.7662 | 9.6398E-02 | 1.6116E-01 | 2.436E-02 | 5.2669E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance from the last surface to the image |  | 1.2721 | mm | 0.0051 | printed | Example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4, r^4: the patent prints +1.4486e-1. Surface 1 is the mirrored middle of the same surface
  and has -1.4486e-1, and only with this value do all rays meet at the printed distance.
- Stop: the movable mirror. Its diameter of 0.4 mm is told for example 1.
- The object point is the pinhole in the middle of the movable mirror, so it lies in the same plane
  as surface 2.
- The magnification at the top is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
