# Disc reading optics, 1 lens, NA 0.6, for substrates of 0.6 and 1.2 mm

- lens: US5754513A/example-17
- source: US5754513A
- example: Example 17, in text.md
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
| 1 | 24.956 | 1.844 | 0.6 |
| 2 | 17.998 | 1.662 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.58 | 2.6 | 1.72623 | asphere |
| 2 | -10.323 | d2 | air | asphere |
| 3 | infinity | d3 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.77562 | 9.4913E-04 | 3.3179E-05 | 4.7118E-06 | -3.4849E-06 |
| 2 | -16.344 | 7.6757E-03 | -1.528E-03 | 8.9672E-05 | 1.7604E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.1052331 | mm | 0.0124 | printed | Example 17 in text.md |
| magnification_1 | magnification | position 1 | -0.14 |  | 0.0006 | printed | Example 17 in text.md |
| f_2 | focal length | position 2 | 3.1052331 | mm | 0.0124 | printed | Example 17 in text.md |
| magnification_2 | magnification | position 2 | -0.204 |  | 0.00082 | printed | Example 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- US5920532A prints A6 of surface 1 as 3.3179E-04. With 3.3179E-05, as here, the light on the axis
  is spread over 0.001 waves, with the other value over 11.
- Aperture: the numerical aperture at the disc is 0.6 at position 1 and 0.593 at position 2.
- Position 1 is for a substrate of 0.6 mm, position 2 for 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
