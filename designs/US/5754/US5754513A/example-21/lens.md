# Disc reading optics, 2 lenses, NA 0.602, for substrates of 0.6 and 1.2 mm

- lens: US5754513A/example-21
- source: US5754513A
- example: Example 21, in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- numerical_aperture: 0.602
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

- Object at a distance of 10.365 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.602. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d2 | d4 | d5 |
|---|---|---|---|
| 1 | 21.5 | 1.38 | 0.6 |
| 2 | 1.13 | 1.184 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.601 | 1.5 | 1.51455 |  |
| 2 | -5.471 | d2 | air |  |
| 3 | 1.911 | 2.8 | 1.49446 | asphere |
| 4 | -3.469 | d4 | air | asphere |
| 5 | infinity | d5 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.60493 | 1.2464E-04 | -1.4937E-04 | 1.3621E-06 | -2.9579E-07 |
| 4 | -15.736 | 5.5294E-03 | -5.4766E-04 | 2.5845E-05 | 1.1238E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, whole system | 10.337302 | mm | 0.0413 | printed | Example 21 in text.md |
| magnification_1 | magnification | position 1 | -0.14 |  | 0.0006 | printed | Example 21 in text.md |
| f_2 | focal length | position 2, whole system | 2.7318163 | mm | 0.0109 | printed | Example 21 in text.md |
| magnification_2 | magnification | position 2 | -0.263 |  | 0.00105 | printed | Example 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- US5920532A prints A10 of surface 4 as 1.1238E-07. Here it is 1.1238E-06, which is a little
  sharper.
- Aperture: the numerical aperture at the disc is 0.602 at position 1 and 0.598 at position 2.
- Position 1 is for a substrate of 0.6 mm, position 2 for 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
