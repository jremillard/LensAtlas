# Disc reading optics, 1 lens, NA 0.6, for substrates of 0.6 and 1.2 mm

- lens: US5754513A/example-14
- source: US5754513A
- example: Example 14, in text.md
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
| 1 | 34.713 | 1.587 | 0.6 |
| 2 | 22.383 | 1.406 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.08 | 3.1 | 1.49446 | asphere |
| 2 | -3.539 | d2 | air | asphere |
| 3 | infinity | d3 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.60863 | -4.2709E-04 | -1.4972E-04 | -1.0456E-06 | -4.6795E-07 |
| 2 | -13.649 | 3.7282E-03 | -2.851E-04 | 1.4993E-05 | 1.8998E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.2410959 | mm | 0.013 | printed | Example 14 in text.md |
| magnification_1 | magnification | position 1 | -0.1 |  | 0.0006 | printed | Example 14 in text.md |
| f_2 | focal length | position 2 | 3.2410959 | mm | 0.013 | printed | Example 14 in text.md |
| magnification_2 | magnification | position 2 | -0.1614 |  | 0.00065 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture at the disc is 0.6 at position 1 and 0.595 at position 2.
- Position 1 is for a substrate of 0.6 mm, position 2 for 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
