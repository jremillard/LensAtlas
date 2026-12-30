# Disc reading optics, 2 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm

- lens: US5754513A/example-19
- source: US5754513A
- example: Example 19, in text.md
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

- Object at a distance of 9.752 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.6. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d2 | d4 | d5 |
|---|---|---|---|
| 1 | 12.5 | 1.83 | 0.6 |
| 2 | 3.85 | 1.65 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.373 | 2 | 1.51455 |  |
| 2 | -7.212 | d2 | air |  |
| 3 | 2.18 | 3.1 | 1.49446 | asphere |
| 4 | -3.775 | d4 | air | asphere |
| 5 | infinity | d5 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.55696 | -1.387E-03 | -2.059E-04 | -5.0433E-06 | -7.197E-07 |
| 4 | -12.741 | 2.5378E-03 | -1.1093E-04 | 1.24E-05 | -2.7403E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, whole system | 3.9470247 | mm | 0.0158 | printed | Example 19 in text.md |
| magnification_1 | magnification | position 1 | -0.18 |  | 0.00072 | printed | Example 19 in text.md |
| f_2 | focal length | position 2, whole system | 3.2389684 | mm | 0.013 | printed | Example 19 in text.md |
| magnification_2 | magnification | position 2 | -0.265 |  | 0.00106 | printed | Example 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- US5920532A prints A4 of surface 3 as -1.3870E-04. With -1.3870E-03, as here, the light on the axis
  is spread over 0.003 waves, with the other value over 6.
- Aperture: the numerical aperture at the disc is 0.6 at position 1 and 0.596 at position 2.
- Position 1 is for a substrate of 0.6 mm, position 2 for 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
