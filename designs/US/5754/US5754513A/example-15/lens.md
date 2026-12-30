# Disc reading optics, 1 lens, NA 0.6, for substrates of 0.6 and 1.2 mm

- lens: US5754513A/example-15
- source: US5754513A
- example: Example 15, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- numerical_aperture: 0.6
- wavelength_um: 0.635
- reading: AI

## Description

Optics between a laser and an optical disc by Konica Corporation from the patent "Information
pick-up apparatus and optical disk apparatus". The objective is a single aspheric lens. It reads
discs with a transparent substrate of 0.6 and 1.2 mm. The laser moves between the two positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the laser wavelength (635 nm). The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.6. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d2 | d3 |
|---|---|---|---|
| 1 | 29.47 | 1.83 | 0.6 |
| 2 | 20.819 | 1.649 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.18 | 3.1 | 1.49446 | asphere |
| 2 | -3.775 | d2 | air | asphere |
| 3 | infinity | d3 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.55696 | -1.387E-03 | -2.059E-04 | -5.0433E-06 | -7.197E-07 |
| 2 | -12.741 | 2.5378E-03 | -1.1093E-04 | 1.24E-05 | -2.7403E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.125 |  | 0.0006 | printed | Example 15 in text.md |
| magnification_2 | magnification | position 2 | -0.1839 |  | 0.00074 | printed | Example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture at the disc is 0.6 at position 1 and 0.596 at position 2.
- Position 1 is for a substrate of 0.6 mm, position 2 for 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
