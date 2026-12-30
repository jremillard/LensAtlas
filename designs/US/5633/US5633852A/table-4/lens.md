# Collimator for a laser diode, 9 mm

- lens: US5633852A/table-4
- source: US5633852A
- example: Table 4, in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

Makes the light of a laser diode parallel in an optical disc drive, second embodiment. A single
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
| 1 | 5.285 | 2.25 | 1.48617 / 57.4 | asphere |
| 2 | -21.884 | 5.58 | air | asphere |
| 3 | infinity | 0.25 | 1.51072 / 64.1 | cover glass of the laser |
| 4 | infinity | 2 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.59 | -2.2838E-06 | -2.509E-07 | -1.1297E-08 |
| 2 | 0 | 0 | -4.561E-07 | 9.404E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.03 | printed | Table 4 |
| bf_total | distance from surface 2 to the light source |  | 7.83 | mm | 0.03 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the table from the laser to the lens. Here it is turned around, so that parallel
  light comes in and is focused on the laser.
- The printed distance from the light source to the lens, 7.83, includes the cover glass of the
  laser. The place of the glass is not printed; it has no influence, and 2 mm from the source is a
  free choice.
- The patent gives the indexes without naming the wavelength. The laser of such devices has about
  780 nm. The text is about the change of focus with the color.
- The text prints the radii as "2 1.884" and "-- 5.285": 21.884 and -5.285. The printed focal length
  and distance come out so.
- The table was read by an AI from the text of the patent and traced before it was taken.
