# Disc reading optics, 2 lenses, NA 0.36, for a substrate of 1.2 mm

- lens: US5754513A/example-2
- source: US5754513A
- example: Example 2, in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.36
- wavelength_um: 0.635
- reading: AI

## Description

Optics between a laser and an optical disc by Konica Corporation from the patent "Information
pick-up apparatus and optical disk apparatus". The objective is a single aspheric lens. A second
lens between it and the laser changes how strongly the light spreads. It reads discs with a
transparent substrate of 1.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the laser wavelength (635 nm). The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.55 from surface 1.
- Stop: surface 5, diameter 2.43.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.514546 | plate of the laser unit (hologram beam splitter) |
| 2 | infinity | 15.4 | air |  |
| 3 | 20.58 | 1.2 | 1.87833 |  |
| 4 | 156 | 9.6 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | 2.0282 | 2.6 | 1.4981 | asphere |
| 7 | -5.2236 | 1.328 | air | asphere |
| 8 | infinity | 1.2 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.54772 | 5.0718E-04 | 3.256E-05 | -6.0919E-06 | -1.6366E-06 |
| 7 | -21.8737 | 9.8897E-03 | -2.9123E-03 | 5.7052E-04 | -5.0245E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.158 |  | 0.00063 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For a disc with a substrate of 0.6 mm this lens is the same as position 1 of example 1. For 1.2 mm
  the lens behind the laser is turned round; only this position is given here.
- The stop has no radius in the table and is taken as a plane.
- Aperture: the numerical aperture at the disc is 0.36.
- The table was read by an AI from the text of the patent and traced before it was taken.
