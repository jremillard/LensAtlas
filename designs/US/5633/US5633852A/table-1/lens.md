# Collimator for a laser diode, 8 mm

- lens: US5633852A/table-1
- source: US5633852A
- example: Table 1, in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

Makes the light of a laser diode parallel in an optical disc drive, first embodiment. A single
aspheric lens. By Asahi Optical (Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm. The Abbe number is at the d line (587.6 nm). The text says that both
  are at the d line, but 1.51072 is the index of the glass BK7 at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.441 | 2 | 1.43107 / 95.0 | asphere |
| 2 | -13.337 | 4.75 | air | asphere |
| 3 | infinity | 0.25 | 1.51072 / 64.1 | cover glass of the laser |
| 4 | infinity | 2 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.784 | -2.6953E-06 | -5.4087E-07 | -4.1566E-08 | -9.3681E-09 |
| 2 | 0 | 0 | -7.7473E-07 | -9.7834E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.03 | printed | Table 1 |
| bf_total | distance from surface 2 to the light source |  | 7 | mm | 0.03 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the table from the laser to the lens. Here it is turned around, so that parallel
  light comes in and is focused on the laser.
- The printed distance from the light source to the lens, 7, includes the cover glass of the laser.
  The place of the glass is not printed; it has no influence, and 2 mm from the source is a free
  choice.
- The patent gives the indexes without naming the wavelength. The laser of such devices has about
  780 nm. The text is about the change of focus with the color.
- The table was read by an AI from the text of the patent and traced before it was taken.
