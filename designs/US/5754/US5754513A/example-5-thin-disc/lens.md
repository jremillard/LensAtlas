# Disc reading optics, 2 lenses, NA 0.55, for a substrate of 0.8 mm

- lens: US5754513A/example-5-thin-disc
- source: US5754513A
- example: Example 5, FIG. 13, in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.55
- wavelength_um: 0.635
- reading: AI

## Description

Optics between a laser and an optical disc by Konica Corporation from the patent "Information
pick-up apparatus and optical disk apparatus". The objective is a single aspheric lens. A second
lens between it and the laser changes how strongly the light spreads. It reads discs with a
transparent substrate of 0.8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the laser wavelength (635 nm). The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.55 from surface 1.
- Stop: surface 4.
- Aperture: numerical aperture 0.55. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.514546 | plate of the laser unit (hologram beam splitter) |
| 2 | infinity | 16.2 | air |  |
| 3 | -2.9942 | 1.3 | 1.4981 |  |
| 4 | -3.0208 | 1.5 | air | stop, asphere |
| 5 | 1.9095 | 2.7 | 1.4981 | asphere |
| 6 | -2.9131 | 1.162 | air | asphere |
| 7 | infinity | 0.8 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0.03174 | 8.2371E-04 | 2.1896E-04 | -4.7237E-06 | 1.184E-05 | -2.131E-06 |
| 5 | -1.7574 | 1.8932E-02 | -1.2233E-03 | 1.8861E-04 | -9.3147E-06 | 0 |
| 6 | -9.20981 | 6.1162E-03 | -1.5274E-04 | -1.4276E-04 | 1.7874E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.129 |  | 0.0006 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A weak lens (surfaces 3 and 4) is put in front of the objective lens of example 5 for a disc with
  a substrate of 0.8 mm instead of 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
