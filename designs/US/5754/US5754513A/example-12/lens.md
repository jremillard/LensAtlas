# Disc reading optics, 2 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm

- lens: US5754513A/example-12
- source: US5754513A
- example: Example 12, in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- numerical_aperture: 0.6
- wavelength_um: 0.635
- reading: AI

## Description

Optics between a laser and an optical disc by Konica Corporation from the patent "Information
pick-up apparatus and optical disk apparatus". The objective is a single aspheric lens. A second
lens between it and the laser changes how strongly the light spreads. It reads discs with a
transparent substrate of 0.6 and 1.2 mm. The two positions differ in the place of the parts, which
cancels the spherical aberration of the thicker substrate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the laser wavelength (635 nm). The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.55 from surface 1.
- Stop: surface 5.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | stop diameter | d2 | d4 | d5 | d7 | d8 |
|---|---|---|---|---|---|---|
| 1 | 3.998 | 21.62 | 2.7 | 0 | 1.531 | 0.6 |
| 2 | 3.724 | 14 | 1.1 | 2 | 1.343 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.514546 | plate of the laser unit (hologram beam splitter) |
| 2 | infinity | d2 | air |  |
| 3 | 90.325 | 1.5 | 1.4981 | asphere |
| 4 | -14.364 | d4 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | 2.0282 | 2.6 | 1.4981 | asphere |
| 7 | -5.2236 | d7 | air | asphere |
| 8 | infinity | d8 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -290.104 | -1.5229E-05 | 2.9716E-05 | -4.9564E-06 | 2.9132E-07 |
| 4 | 0.2003 | -1.4252E-05 | 2.5238E-05 | -3.8308E-06 | 2.1154E-07 |
| 6 | -0.54772 | 5.0718E-04 | 3.256E-05 | -6.0919E-06 | -1.6366E-06 |
| 7 | -21.8737 | 9.8897E-03 | -2.9123E-03 | 5.7052E-04 | -5.0245E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.1331 |  | 0.0006 | printed | Example 12 in text.md |
| magnification_2 | magnification | position 2 | -0.19 |  | 0.00076 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second position is printed as a list of changed spaces. For it the diaphragm of the objective
  lens is replaced by another one 2 mm in front of it.
- The patent prints the first magnification without its minus sign.
- Aperture: the numerical aperture at the disc is 0.6 at position 1 and 0.55 at position 2.
- Position 1 is for a substrate of 0.6 mm, position 2 for 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
