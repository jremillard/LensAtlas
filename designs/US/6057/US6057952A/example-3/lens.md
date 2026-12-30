# Scanning confocal objective with two mirrors for an endoscope, example 3

- lens: US6057952A/example-3
- source: US6057952A
- example: Example 3, in text.md
- type: miniature microscope objective, mirrors
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.09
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
| 1 | even asphere | 0.9862 | -1.5318 | mirror | fixed mirror on the middle of the lens |
| 2 | sphere | infinity | 1.5318 | mirror | movable mirror |
| 3 | sphere | infinity | 0 | air | stop |
| 4 | even asphere | 0.9862 | 0.7 | 1.51462/64.14 |  |
| 5 | even asphere | -0.8255506 | 1.131 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.6285 | -5.5146E-01 | -4.0968E-01 | -3.8277E-01 | 5.7275E-01 | 1.3536E-01 | -1.0221E-01 | -2.0457E-01 |
| 4 | -0.6285 | -5.5146E-01 | -4.0968E-01 | -3.8277E-01 | 5.7275E-01 | 1.3536E-01 | -1.0221E-01 | -2.0457E-01 |
| 5 | 0.0067 | 3.2057E-02 | -7.271E-02 | -6.2886E-02 | 3.6925E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance from the last surface to the image |  | 1.131 | mm | 0.0045 | printed | Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 5 has a term with r^2 (-0.071240) in the patent. It was put into the radius, which is
  -0.9356 in the patent.
- Up to a numerical aperture of 0.2 the path difference is below 0.06 waves. At 0.25, the edge of
  the movable mirror, rays focus 0.03 mm too short.
- Stop: the movable mirror. Its diameter of 0.4 mm is told for example 1.
- The object point is the pinhole in the middle of the movable mirror, so it lies in the same plane
  as surface 2.
- The magnification at the top is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
