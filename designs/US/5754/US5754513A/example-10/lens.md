# Disc reading optics, 2 lenses, NA 0.6, for substrates of 0.6 and 1.2 mm

- lens: US5754513A/example-10
- source: US5754513A
- example: Example 10, in text.md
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
| 1 | 4.08 | 23.9 | 3 | 1.51 | 0.6 |
| 2 | 4.08 | 14.51 | 12.58 | 1.32 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.51455 | plate of the laser unit (hologram beam splitter) |
| 2 | infinity | d2 | air |  |
| 3 | -156 | 1.2 | 1.8292 |  |
| 4 | -19.5513 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 2.4 | 2.6 | 1.69404 | asphere |
| 7 | -78.2277 | d7 | air | asphere |
| 8 | infinity | d8 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.22769 | -1.4079E-03 | -1.8562E-04 | -2.2586E-05 | -2.487E-06 |
| 7 | -21.22 | 1.1864E-02 | -3.2315E-03 | 8.9784E-04 | -6.5119E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1, whole system | 3.34 | mm | 0.0134 | printed | Example 10 in text.md |
| magnification_1 | magnification | position 1 | -0.125 |  | 0.00094 | printed | Example 10 in text.md |
| magnification_2 | magnification | position 2 | -0.16393 |  | 0.00161 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture at the disc is 0.6 at position 1 and 0.59 at position 2.
- Position 1 is for a substrate of 0.6 mm, position 2 for 1.2 mm.
- The magnifications are printed as fractions: -1/8.0 and -1/6.1.
- The table was read by an AI from the text of the patent and traced before it was taken.
