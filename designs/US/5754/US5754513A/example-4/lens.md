# Disc reading optics, 3 lenses, NA 0.55, for a substrate of 1.2 mm

- lens: US5754513A/example-4
- source: US5754513A
- example: Example 4, in text.md
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.55
- wavelength_um: 0.635
- reading: AI

## Description

Optics between a laser and an optical disc by Konica Corporation from the patent "Information
pick-up apparatus and optical disk apparatus". The objective is a single aspheric lens. Other lenses
between it and the laser change how strongly the light spreads. It reads discs with a transparent
substrate of 1.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the laser wavelength (635 nm). The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.55 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.55. It is the one on the side of the image.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.514546 | plate of the laser unit (hologram beam splitter) |
| 2 | infinity | 21.9 | air |  |
| 3 | -10.2174 | 1 | 1.4981 |  |
| 4 | -23.0258 | 1 | air | asphere |
| 5 | -156 | 1.2 | 1.87833 |  |
| 6 | -20.58 | 3.06 | air |  |
| 7 | 2.0282 | 2.6 | 1.4981 | asphere |
| 8 | -5.2236 | 1.367 | air | asphere |
| 9 | infinity | 1.2 | 1.58 | disc substrate, a cover plate |

Materials are the refractive index at 635 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 14.94238 | 1.6539E-04 | 6.9517E-05 | 8.2519E-06 | -4.6438E-06 |
| 7 | -0.54772 | 5.0718E-04 | 3.256E-05 | -6.0919E-06 | -1.6366E-06 |
| 8 | -21.8737 | 9.8897E-03 | -2.9123E-03 | 5.7052E-04 | -5.0245E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 1.2 | mm | 0.01 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the first plate is printed 1. With 1.514546, as in all other examples, the
  magnification is -0.1155, which is the ratio of the printed apertures (0.064 / 0.55 = 0.116), and
  the focus falls on the recording surface; so it is given.
- Misprint corrected: A6 of surface 4 is printed 6.9517E-04. With it the light on the axis is spread
  over 1.9 waves (rms). With 6.9517E-05 it is 0.0006 waves; the patent prints 0.001.
- The patent prints the magnification -0.064, which is the aperture on the side of the laser. It is
  not used.
- The table was read by an AI from the text of the patent and traced before it was taken.
