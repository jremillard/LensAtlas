# Objective for optical discs, 3 mm

- lens: US5633852A/table-13
- source: US5633852A
- example: Table 13, in text.md
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

Focuses the laser through the 1.2 mm thick protective layer of an optical disc, fourth embodiment. A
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
| 1 | 1.864 | 1.5 | 1.51072 / 64.1 | asphere |
| 2 | -6.262 | 1.42 | air | asphere |
| 3 | infinity | 1.2 | 1.57346 | protective layer of the disc |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.55 | 5.8571E-06 | 7.8997E-07 | 6.0337E-07 | -4.6078E-07 |
| 2 | 0 | 1.6787E-04 | -2.9578E-05 | 1.203E-06 | 2.7705E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the protective layer, the last surface.
- The patent gives the indexes without naming the wavelength. The laser of such devices has about
  780 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
