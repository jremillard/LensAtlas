# Disc reading optics, 2 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm

- lens: US5754513A/example-11
- source: US5754513A
- example: Example 11, in text.md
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

| position | stop diameter | d2 | d4 | d7 | d8 |
|---|---|---|---|---|---|
| 1 | 4.08 | 36.96 | 3 | 1.6 | 0.6 |
| 2 | 4.08 | 16.22 | 23.92 | 1.42 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.51455 | plate of the laser unit (hologram beam splitter) |
| 2 | infinity | d2 | air |  |
| 3 | -339.3412 | 1.2 | 1.8292 |  |
| 4 | -30.2635 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 2.05 | 2.6 | 1.49005 | asphere |
| 7 | -5.187 | d7 | air | asphere |
| 8 | infinity | d8 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.46211 | -8.1009E-04 | -1.8077E-04 | -2.3378E-05 | -8.71E-06 |
| 7 | -20.447 | 9.1069E-03 | -3.5507E-03 | 7.8952E-04 | -6.8843E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.08475 |  | 0.00043 | printed | Example 11 in text.md |
| magnification_2 | magnification | position 2 | -0.11236 |  | 0.00076 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a focal length of 3.31 mm for the whole system at position 1. The lens gives
  3.408, although both magnifications, the apertures and the focus are right. So the number is not
  used.
- Aperture: the numerical aperture at the disc is 0.6 at position 1 and 0.59 at position 2.
- Position 1 is for a substrate of 0.6 mm, position 2 for 1.2 mm.
- The magnifications are printed as fractions: -1/11.8 and -1/8.9.
- The table was read by an AI from the text of the patent and traced before it was taken.
