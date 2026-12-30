# Disc reading optics, 2 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm

- lens: US5754513A/example-24
- source: US5754513A
- example: Example 24, in text.md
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

- Object at a distance of 6.924 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.6. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d2 | d4 | d5 |
|---|---|---|---|
| 1 | 12.5 | 1.844 | 0.6 |
| 2 | 5.545 | 1.663 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.98 | 2 | 1.51455 |  |
| 2 | -6.831 | d2 | air |  |
| 3 | 2.58 | 2.6 | 1.72623 | asphere |
| 4 | -10.323 | d4 | air | asphere |
| 5 | infinity | d5 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.77562 | 9.4913E-04 | 3.3179E-05 | 4.7118E-06 | -3.4849E-06 |
| 4 | -16.344 | 7.6757E-03 | -1.528E-03 | 8.9672E-05 | 1.7604E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, whole system | 3.9454953 | mm | 0.0158 | printed | Example 24 in text.md |
| magnification_1 | magnification | position 1 | -0.2 |  | 0.0008 | printed | Example 24 in text.md |
| f_2 | focal length | position 2, whole system | 3.142776 | mm | 0.0126 | printed | Example 24 in text.md |
| magnification_2 | magnification | position 2 | -0.291 |  | 0.00116 | printed | Example 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A10 of surface 3 is printed +3.48490E-06. With it the light on the axis is
  spread over 5 waves (rms). US5920532A prints -3.48490E-06 for the same example, and example 17 has
  the same lens with this sign; with it 0.001 waves are left.
- Aperture: the numerical aperture at the disc is 0.6 at position 1 and 0.593 at position 2.
- Position 1 is for a substrate of 0.6 mm, position 2 for 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
