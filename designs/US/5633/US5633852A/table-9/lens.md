# Objective for optical discs, 3 mm

- lens: US5633852A/table-9
- source: US5633852A
- example: Table 9, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

Focuses the laser through the 1.2 mm thick protective layer of an optical disc, third embodiment. A
single aspheric lens; its color error is corrected elsewhere in the light path. By Asahi Optical
(Pentax).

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
| 1 | 2.094 | 1.8 | 1.61139 / 63.4 | asphere |
| 2 | -9.959 | 1.26 | air | asphere |
| 3 | infinity | 1.2 | 1.57346 | protective layer of the disc |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.642 | 2.241E-05 | 1.6361E-06 | 3.2969E-09 | -3.0072E-07 |
| 2 | 0 | 1.2012E-04 | -2.3399E-05 | -1.9418E-06 | 9.3423E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the protective layer, the last surface.
- The patent gives the indexes without naming the wavelength. The laser of such devices has about
  780 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
