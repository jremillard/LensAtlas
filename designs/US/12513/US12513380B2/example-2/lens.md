# Relay lens for an eye inspection device, 1.16x

- lens: US12513380B2/example-2
- source: US12513380B2
- example: Second numerical example, in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.16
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

- Object at a distance of 12.24 from surface 1.
- Stop: surface 5.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -149.06 | 5.1 | 1.516 |  |
| 2 | -28.91 | 22.95 | air |  |
| 3 | 41.39 | 5.1 | 1.487 |  |
| 4 | -91.85 | 21.78 | air |  |
| 5 | infinity | 15.74 | air | aperture stop |
| 6 | 927.76 | 5.1 | 1.487 |  |
| 7 | -25.97 | 20 | air |  |
| 8 | infinity | 19.13 | air | beam splitter (one plane) |
| 9 | 112.77 | 5.1 | 1.516 |  |
| 10 | -52.53 | 16.73 | air |  |

Materials are given by index; the Abbe numbers are 64.14 for 1.516 and 70.23 for 1.487.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -1.16 |  | 0.012 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the picture that the eye forms in the air, 12.24 in front of surface 1.
- The paraxial image lies 17.92 behind the last surface, 1.19 behind the printed plane; spherical
  aberration draws the light of a wider beam toward it.
- **Doubtful values:** `magnification` is printed 1.16, calculated 1.169.
- The table was read by an AI from the text of the patent and traced before it was taken.
