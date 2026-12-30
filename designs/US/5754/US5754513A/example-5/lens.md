# Disc reading optics, 1 lens, NA 0.55, for a substrate of 1.2 mm

- lens: US5754513A/example-5
- source: US5754513A
- example: Example 5, FIG. 12, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.55
- wavelength_um: 0.635
- reading: AI

## Description

Optics between a laser and an optical disc by Konica Corporation from the patent "Information
pick-up apparatus and optical disk apparatus". The objective is a single aspheric lens. It reads
discs with a transparent substrate of 1.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the laser wavelength (635 nm). The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.55 from surface 1.
- Stop: surface 3.
- Aperture: numerical aperture 0.55. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.514546 | plate of the laser unit (hologram beam splitter) |
| 2 | infinity | 17 | air |  |
| 3 | infinity | 2 | air | stop |
| 4 | 1.9095 | 2.7 | 1.4981 | asphere |
| 5 | -2.9131 | 1.162 | air | asphere |
| 6 | infinity | 1.2 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.7574 | 1.8932E-02 | -1.2233E-03 | 1.8861E-04 | -9.3147E-06 |
| 5 | -9.20981 | 6.1162E-03 | -1.5274E-04 | -1.4276E-04 | 1.7874E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.145 |  | 0.0006 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective lens is made for a substrate of 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
