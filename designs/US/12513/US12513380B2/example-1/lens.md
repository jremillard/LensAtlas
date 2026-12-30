# Relay lens for an eye inspection device, 0.8x

- lens: US12513380B2/example-1
- source: US12513380B2
- example: First numerical example, in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.8
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Canon that carries the picture made by both eyes of a person to one image sensor,
from the patent "Optical system and inspection apparatus". The device shines light into the eyes and
sees from the light that comes back where the person looks.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).

## System

- Object at a distance of 40.45 from surface 1.
- Stop: surface 5.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.14 | 5 | 1.516 |  |
| 2 | -83.95 | 28.08 | air |  |
| 3 | 29.06 | 5 | 1.516 |  |
| 4 | 85.61 | 28.15 | air |  |
| 5 | infinity | 32.44 | air | aperture stop |
| 6 | 1790.48 | 5 | 1.516 |  |
| 7 | -29.6 | 9.23 | air |  |
| 8 | 99.88 | 5 | 1.516 |  |
| 9 | -108.1 | 22.97 | air |  |

Materials are given by index; the Abbe number of 1.516 is 64.14.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.8 |  | 0.005 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the picture that the eye forms in the air, 40.45 in front of surface 1.
- The paraxial image lies 23.70 behind the last surface, 0.73 behind the printed plane; spherical
  aberration draws the light of a wider beam toward it.
- The table was read by an AI from the text of the patent and traced before it was taken.
